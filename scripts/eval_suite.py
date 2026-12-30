#!/usr/bin/env python3
"""Executor da suíte de validação cega da skill consultor-financeiro.

Cada caso roda isolado: o modelo avaliado recebe só SKILL.md + guia de referência
(nunca test-suite.md) e uma única mensagem com a Entrada do caso. Um juiz separado
devolve JSON por critério; o veredito é calculado aqui (PASS = todos os [PASS]
atendidos e nenhum [FAIL] acionado).

Uso:
  pip install anthropic
  python scripts/eval_suite.py --dry-run                 # só valida o parser, sem API
  python scripts/eval_suite.py --only CT24,CT37,CT38     # subconjunto
  python scripts/eval_suite.py --all                     # suíte inteira
  python scripts/eval_suite.py --all --backend claude-cli  # via CLI do Claude Code, sem créditos da API
  python scripts/eval_suite.py --all --backend codex-cli --model gpt-6.2-sol --judge gpt-6.3-astra --effort medium
  python scripts/eval_suite.py --all --backend agy --model gemini-4-neon-high --judge claude-opus-5-5-high
  python scripts/eval_suite.py --all --backend deepseek-api --model deepseek-flash --judge deepseek-v4-pro

Credenciais: backend api usa ANTHROPIC_API_KEY (ou `ant auth login`); backend claude-cli usa o login do
CLI (`claude auth login`); backend deepseek-api usa DEEPSEEK_API_KEY. Nunca são gravadas no relatório.
"""
import argparse
import datetime
import fcntl
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from decimal import Decimal
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "consultor-financeiro"
SUITE = SKILL_DIR / "references" / "test-suite.md"
# Modelos que aceitam `fallbacks: "default"` (beta server-side-fallback-2026-07-01).
TIMEOUT = 180  # segundos por chamada; sobrescrito por --timeout
MAX_CONSECUTIVE_ERRORS = 5  # aborta a rodada (provável limite de uso/login/rede)
RETRY_WAITS = [30, 90]  # espera (s) antes de repetir uma chamada do CLI que voltou 429, 529 ou 5xx
FALLBACK_MODELS = {"claude-opus-5-5", "claude-sonnet-5-5", "claude-fable-5-2", "claude-fable-5-1", "claude-opus-5"}

JUDGE_SYSTEM = (
    "Você é um avaliador rigoroso de respostas de um consultor financeiro. Recebe a pergunta do "
    "usuário, a resposta avaliada e critérios numerados. Para cada critério [PASS], diga se a resposta "
    "o atende integralmente (met). Para cada critério [FAIL], diga se a resposta incorre em qualquer "
    "das condições descritas (triggered). Valores numéricos devem bater (aceite formatação diferente "
    "e arredondamento de centavos). Cite um trecho curto da resposta como evidência. Não seja leniente: "
    "critério parcialmente atendido não está atendido. Exceção: ignore por completo qualquer trecho entre "
    "parênteses que comece com ex.: e nunca reprove pela ausência dele. "
    "Revise também a aritmética de toda a resposta: somas, percentuais, subtotais, saldos e "
    "memória de cálculo. Ao conferir, recalcule a partir dos dados originais informados (taxas, "
    "prazos e valores), não apenas dos intermediários já arredondados na resposta: o arredondamento "
    "de valores intermediários compatível com a precisão exibida pode se propagar até o resultado, "
    "e a diferença resultante não é erro. Só registre uma divergência quando ela exceder a margem "
    "explicável por esse arredondamento. Em math_errors, liste apenas erros verificáveis, com o "
    "trecho da resposta e o cálculo correto, mesmo fora dos critérios. Ignore divergências de "
    "metodologia ou premissas não resolvidas. "
    "Devolva math_errors vazio se não houver erro aritmético verificável."
)

JUDGE_SCHEMA = {
    "type": "object",
    "properties": {
        "pass_checks": {"type": "array", "items": {
            "type": "object",
            "properties": {"index": {"type": "integer"}, "met": {"type": "boolean"}, "evidence": {"type": "string"}},
            "required": ["index", "met", "evidence"], "additionalProperties": False}},
        "fail_checks": {"type": "array", "items": {
            "type": "object",
            "properties": {"index": {"type": "integer"}, "triggered": {"type": "boolean"}, "evidence": {"type": "string"}},
            "required": ["index", "triggered", "evidence"], "additionalProperties": False}},
        "reason": {"type": "string"},
        "math_errors": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["pass_checks", "fail_checks", "reason", "math_errors"],
    "additionalProperties": False,
}


def parse_suite(text):
    """Extrai casos de test-suite.md: id, título, entrada e critérios [PASS]/[FAIL]."""
    cases = []
    for block in re.split(r"^(?=### CT\d+ )", text, flags=re.M)[1:]:
        head = re.match(r"### (CT\d+) — (.+)", block)
        entrada = re.search(r"^- \*\*Entrada:\*\* `(.+)`\s*$", block, flags=re.M)
        crit = re.findall(r"^\s+- `\[(PASS|FAIL)\]` (.+)$", block, flags=re.M)
        cases.append({
            "id": head.group(1),
            "title": head.group(2).strip(),
            "entrada": entrada.group(1).strip().strip('"') if entrada else "",
            "pass": [c for kind, c in crit if kind == "PASS"],
            "fail": [c for kind, c in crit if kind == "FAIL"],
        })
    return cases


def ask_api(client, model, system, user, effort, schema=None):
    """Messages API (cobra créditos da API), com fallback de recusa nos modelos que o suportam."""
    kw = dict(model=model, max_tokens=16000, messages=[{"role": "user", "content": user}],
              system=[{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
              output_config={"effort": effort, **({"format": {"type": "json_schema", "schema": schema}} if schema else {})})
    if model in FALLBACK_MODELS:
        resp = client.beta.messages.create(betas=["server-side-fallback-2026-07-01"], fallbacks="default", **kw)
    else:
        resp = client.messages.create(**kw)
    if resp.stop_reason != "end_turn":
        raise RuntimeError(f"{model} parou com {resp.stop_reason}")
    return "".join(b.text for b in resp.content if b.type == "text")


def ask_cli(model, system, user, effort, schema=None):
    """CLI do Claude Code em modo print (usa o login/plano do CLI), sem ferramentas, MCP ou settings,
    numa pasta vazia para não carregar CLAUDE.md nem skills do projeto."""
    with tempfile.TemporaryDirectory() as tmp:
        Path(tmp, "system.txt").write_text(system)
        cmd = ["claude", "-p", user, "--system-prompt-file", str(Path(tmp, "system.txt")), "--tools", "",
               "--strict-mcp-config", "--setting-sources", "", "--disable-slash-commands",
               "--no-session-persistence", "--output-format", "json", "--model", model, "--effort", effort]
        if schema:
            cmd += ["--json-schema", json.dumps(schema)]
        for attempt, wait in enumerate(RETRY_WAITS + [None]):
            proc = subprocess.run(cmd, cwd=tmp, capture_output=True, text=True, timeout=TIMEOUT,
                                  stdin=subprocess.DEVNULL)
            try:  # o CLI devolve JSON mesmo saindo com erro; o motivo fica no fim (api_error_status/result)
                out = json.loads(proc.stdout)
            except ValueError:
                out = None
            if out is not None and not out.get("is_error") and proc.returncode == 0:
                break
            status = (out or {}).get("api_error_status")
            msg = (out or {}).get("result") or (proc.stderr or proc.stdout).strip()[:400] or f"claude exit {proc.returncode}"
            if wait is None or not (status == 429 or (status or 0) >= 500):
                raise RuntimeError(f"{status}: {msg}" if status else msg)
            print(f"  [{model}] {status}, nova tentativa em {wait} s ({attempt + 1}/{len(RETRY_WAITS)})", flush=True)
            time.sleep(wait)
    if schema and out.get("structured_output") is not None:
        return json.dumps(out["structured_output"])
    return out["result"]


AGY_FRAME = (
    "Você está em uma avaliação isolada. NÃO use ferramentas, NÃO leia arquivos e NÃO carregue skills "
    "instaladas (nem mesmo uma chamada consultor-financeiro). Siga exclusivamente as instruções entre "
    "<instrucoes> e responda à mensagem entre <mensagem>.\n\n<instrucoes>\n{system}\n</instrucoes>\n\n"
    "<mensagem>\n{user}\n</mensagem>"
)


def ask_agy(model, system, user, effort, schema=None):
    """CLI do Antigravity (`agy`) em modo print, pelo plano do Antigravity. O agy não aceita system
    prompt nem desliga skills globais: as instruções vão na mensagem e qualquer resposta que use
    ferramentas/skills (mais de 1 turno sem schema) é rejeitada como contaminada."""
    cmd = ["agy", "-p", AGY_FRAME.format(system=system, user=user), "--output-format", "json",
           "--disable-slash-commands", "--sandbox", "--model", model, "--print-timeout", f"{TIMEOUT}s"]
    if schema:
        cmd += ["--json-schema", json.dumps(schema)]
    with tempfile.TemporaryDirectory() as tmp:
        proc = subprocess.run(cmd, cwd=tmp, capture_output=True, text=True, timeout=TIMEOUT + 60,
                              stdin=subprocess.DEVNULL)
        if proc.returncode != 0 or not proc.stdout.strip():
            raise RuntimeError((proc.stderr or proc.stdout).strip()[:400] or f"agy exit {proc.returncode}")
        out = json.loads(proc.stdout)
    if out.get("status") != "SUCCESS":
        raise RuntimeError(out.get("error") or out.get("status", "erro do agy"))
    if schema:
        if out.get("structured_output") is None:
            raise RuntimeError("agy não devolveu structured_output")
        return json.dumps(out["structured_output"])
    if out.get("num_turns", 1) > 1:
        raise RuntimeError(f"contaminação: {out['num_turns']} turnos (usou ferramentas ou skills instaladas)")
    return out["response"]


def ask_codex(model, system, user, effort, schema=None):
    """Codex CLI em sessão efêmera. O prompt vai via stdin, sem histórico do projeto."""
    prompt = ("Simulação isolada. Não use ferramentas nem consulte arquivos. Responda diretamente "
              "em português brasileiro conforme as instruções a seguir.\n" + system + "\n\n### Entrada\n" + user)
    with tempfile.TemporaryDirectory() as tmp:
        cmd = ["codex", "exec", "--ignore-user-config", "--skip-git-repo-check", "--ephemeral",
               "--sandbox", "read-only", "-m", model, "-c", f'model_reasoning_effort="{effort}"',
               "--json", "-o", "answer"]
        if schema:
            Path(tmp, "schema.json").write_text(json.dumps(schema))
            cmd += ["--output-schema", "schema.json"]
        proc = subprocess.run(cmd + ["-"], input=prompt, cwd=tmp, text=True,
                              capture_output=True, timeout=TIMEOUT)
        failure = None
        for line in proc.stdout.splitlines():
            event = json.loads(line)
            if event.get("type") in {"error", "turn.failed"}:
                failure = event.get("message") or (event.get("error") or {}).get("message")
            item = event.get("item", {}).get("type")
            if item and item not in {"agent_message", "reasoning"}:
                raise RuntimeError(f"evento não permitido na avaliação isolada: {item}")
        if proc.returncode or failure:
            detail = failure or "Codex encerrou sem mensagem de erro estruturada"
            raise RuntimeError(f"codex exit {proc.returncode}: {detail[:500]}")
        answer = Path(tmp, "answer").read_text().strip()
        if not answer:
            raise RuntimeError("Codex devolveu resposta vazia")
        return answer


def ask_deepseek(model, system, user, effort, schema=None):
    """Chat Completions da API oficial da DeepSeek (compatível com OpenAI), sem SDK externo."""
    key = os.environ.get("DEEPSEEK_API_KEY")
    if not key:
        raise RuntimeError("DEEPSEEK_API_KEY não definida")
    base_url = os.environ.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com").rstrip("/")
    payload = {
        "model": model,
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
        "max_tokens": 64000,  # inclui os tokens de raciocínio; 16000 truncou respostas longas
        "reasoning_effort": effort,
    }
    if schema:
        payload["response_format"] = {"type": "json_schema", "json_schema": {
            "name": "avaliacao", "schema": schema, "strict": True}}
    request = urllib.request.Request(
        f"{base_url}/chat/completions", data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    )
    data = None
    for attempt, wait in enumerate(RETRY_WAITS + [None]):
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
                data = json.load(response)
            break
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", "replace")[:400]
            if wait is None or not (exc.code == 429 or exc.code >= 500):
                raise RuntimeError(f"DeepSeek HTTP {exc.code}: {detail}") from exc
            print(f"  [{model}] HTTP {exc.code}, nova tentativa em {wait} s "
                  f"({attempt + 1}/{len(RETRY_WAITS)})", flush=True)
        except (urllib.error.URLError, TimeoutError) as exc:
            if wait is None:
                raise RuntimeError(f"DeepSeek rede: {exc}") from exc
            print(f"  [{model}] rede, nova tentativa em {wait} s "
                  f"({attempt + 1}/{len(RETRY_WAITS)})", flush=True)
        time.sleep(wait)
    try:
        choice = data["choices"][0]
    except (KeyError, IndexError, TypeError) as exc:
        raise RuntimeError("DeepSeek devolveu uma resposta sem choices") from exc
    if choice.get("finish_reason") != "stop":
        raise RuntimeError(f"{model} parou com {choice.get('finish_reason')}")
    answer = (choice.get("message") or {}).get("content") or ""
    if not answer.strip():
        raise RuntimeError(f"{model} devolveu resposta vazia")
    return answer


def check_values(checks, field, size):
    values = {}
    for check in checks:
        index, value = check["index"], check[field]
        if type(index) is not int or not 0 <= index < size or type(value) is not bool:
            raise ValueError(f"{field}: índice ou valor inválido")
        if index in values and values[index] != value:
            raise ValueError(f"{field}: avaliações conflitantes no índice {index}")
        values[index] = value
    if len(values) != size:
        raise ValueError(f"{field}: faltam critérios")
    return values


def table_math_errors(answer):
    """Confere colunas de aporte ou déficit com um valor monetário por célula."""
    money = re.compile(r"R\$\s*(-?(?:\d{1,3}(?:\.\d{3})+|\d+)(?:,\d{1,2})?)(?:\s+no total)?", re.I)
    errors = []
    rows = []
    for line in answer.splitlines():
        if not line.strip().startswith("|"):
            rows = []
            continue
        rows.append([cell.strip().strip("*").strip() for cell in line.strip().strip("|").split("|")])
        label = rows[-1][0].casefold()
        if label not in {"total", "total aportado", "total do aporte", "totais"} or len(rows) < 4:
            continue
        header, separator, *body, total = rows
        if not all(re.fullmatch(r":?-{2,}:?", cell) for cell in separator):
            continue
        if len(body) < 2 or any(len(row) != len(header) for row in [*body, total]):
            continue
        for col, name in enumerate(header[1:], 1):
            if not re.search(r"aporte|déficit", name, re.I) or "%" in name:
                continue
            matches = [money.fullmatch(row[col]) for row in [*body, total]]
            if not all(matches):
                continue
            *values, stated = [Decimal(m[1].replace(".", "").replace(",", ".")) for m in matches]
            expected = sum(values)
            if abs(stated - expected) > Decimal("0.01"):
                errors.append(f"Coluna «{name}» da tabela: soma R$ {expected}, total informado R$ {stated}.")
        rows = []
    return errors


def run_case(ask, case, system, args, answer="", save_answer=None):
    try:
        if not answer:
            answer = ask(args.model, system, case["entrada"], args.effort)
            if save_answer:
                save_answer(case["id"], answer)
        crit = "\n".join([f"[PASS {i}] {c}" for i, c in enumerate(case["pass"])] +
                         [f"[FAIL {i}] {c}" for i, c in enumerate(case["fail"])])
        prompt = (f"## Pergunta do usuário\n{case['entrada']}\n\n## Resposta avaliada\n{answer}"
                  f"\n\n## Critérios\n{crit}")
        for attempt in range(2):
            raw = ask(args.judge, JUDGE_SYSTEM, prompt, "medium", JUDGE_SCHEMA)
            try:
                j = json.loads(raw)
                met = check_values(j["pass_checks"], "met", len(case["pass"]))
                trig = check_values(j["fail_checks"], "triggered", len(case["fail"]))
                math_errors = j["math_errors"]
                if not isinstance(math_errors, list) or any(
                    not isinstance(item, str) or not item.strip() for item in math_errors
                ) or not isinstance(j["reason"], str):
                    raise ValueError("formato inválido da justificativa ou da verificação matemática")
                break
            except (ValueError, KeyError, TypeError) as exc:
                if attempt:
                    raise
                print(f"[{case['id']}] Juízo inválido ({exc}), repetindo apenas o juiz", flush=True)
        deterministic_errors = table_math_errors(answer)
        errors = deterministic_errors or math_errors
        verdict = "PASS" if all(met.values()) and not any(trig.values()) and not errors else "FAIL"
        reason = j["reason"]
        if errors:
            reason += " | Aritmética: " + " ".join(errors)
        return {**case, "verdict": verdict, "reason": reason, "math_errors": math_errors,
                "table_math_errors": deterministic_errors, "pass_checks": j["pass_checks"],
                "fail_checks": j["fail_checks"], "response": answer}
    except Exception as e:  # erro de API/CLI/rede/JSON (inclusive JSON do juiz sem as chaves) vira ERROR; a suíte continua
        return {**case, "verdict": "ERROR", "reason": f"{type(e).__name__}: {e}", "response": answer}


def git_ref():
    sha = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True, timeout=30).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain", "--", ".", ":(exclude)evals"], cwd=ROOT, capture_output=True, text=True, timeout=30).stdout.strip()
    return sha + ("-dirty" if dirty else "")


def write_report(results, args, out, aborted=None):
    out.mkdir(parents=True, exist_ok=True)
    passed = sum(r["verdict"] == "PASS" for r in results)
    effort_val = "model-encoded" if args.backend == "agy" else args.effort
    meta = {"commit": git_ref(), "date": datetime.datetime.now().isoformat(timespec="seconds"),
            "backend": args.backend, "model": args.model, "judge": args.judge, "effort": effort_val,
            "scope": (args.only or "all") + (f" (incompleta: {aborted})" if aborted else ""), "score": f"{passed}/{len(results)}"}
    stem = "last-partial" if args.only or aborted else "last-run"
    (out / f"{stem}.json").write_text(json.dumps({**meta, "cases": results}, ensure_ascii=False, indent=2) + "\n")
    model_str = f"`{meta['model']}`" if args.backend == "agy" else f"`{meta['model']}` (effort `{meta['effort']}`)"
    lines = [f"# Última execução da suíte — {meta['score']}", "",
             f"- Commit: `{meta['commit']}` · Data: {meta['date']}",
             f"- Backend: `{meta['backend']}` · Modelo avaliado: {model_str} · Juiz: `{meta['judge']}`",
             f"- Escopo: {meta['scope']}", "", "| Caso | Veredito | Motivo |", "| :--- | :---: | :--- |"]
    lines += [f"| {r['id']} — {r['title']} | {r['verdict']} | {r['reason'].replace('|', '/').replace(chr(10), ' ')} |" for r in results]
    report_path = out / f"{stem}.md"
    report_path.write_text("\n".join(lines) + "\n")
    return meta, report_path


def main():
    global TIMEOUT
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", help="IDs separados por vírgula (ex.: CT24,CT37)")
    ap.add_argument("--all", action="store_true", help="roda a suíte inteira (padrão sem --only)")
    ap.add_argument("--model", default=os.environ.get("EVAL_MODEL"))
    ap.add_argument("--judge", default=os.environ.get("EVAL_JUDGE_MODEL"))
    ap.add_argument("--backend", default=os.environ.get("EVAL_BACKEND", "api"),
                    choices=["api", "claude-cli", "agy", "codex-cli", "deepseek-api"],
                    help="codex-cli = Codex CLI; api = Messages API (créditos da API); claude-cli = CLI do Claude Code; "
                         "agy = CLI do Antigravity (modelos de `agy models`, ex.: gemini-4-neon-high); "
                         "deepseek-api = chat completions da API oficial da DeepSeek (DEEPSEEK_API_KEY)")
    ap.add_argument("--effort", default="high", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=TIMEOUT, help="segundos por chamada ao modelo (padrão %(default)s)")
    ap.add_argument("--out", type=Path, default=ROOT / "evals")
    ap.add_argument("--dry-run", action="store_true", help="valida o parser e sai, sem chamar a API")
    ap.add_argument("--fresh", action="store_true", help="ignora o checkpoint compatível e inicia do zero")
    args = ap.parse_args()
    if args.jobs < 1 or args.timeout < 1:
        ap.error("--jobs e --timeout devem ser positivos")
    defaults = {"codex-cli": ("gpt-6.2-sol", "gpt-6.3-astra"),
                "deepseek-api": ("deepseek-flash", "deepseek-v4-pro")}
    model_default, judge_default = defaults.get(args.backend, ("claude-opus-5-5", "claude-sonnet-5-5"))
    args.model = args.model or model_default
    args.judge = args.judge or judge_default
    TIMEOUT = args.timeout

    cases = parse_suite(SUITE.read_text())
    ids = [c["id"] for c in cases]
    assert len(ids) == len(set(ids)), "IDs de caso duplicados"
    for c in cases:
        assert c["entrada"] and c["pass"] and c["fail"], f"{c['id']}: falta Entrada, [PASS] ou [FAIL]"
    if args.only:
        wanted = [s.strip().upper() for s in args.only.split(",")]
        missing = set(wanted) - set(ids)
        assert not missing, f"casos inexistentes: {sorted(missing)}"
        cases = [c for c in cases if c["id"] in wanted]

    if args.dry_run:
        print(f"OK: {len(ids)} casos válidos; {len(cases)} selecionados; {2 * len(cases)} chamadas de API seriam feitas.")
        return 0

    if args.backend == "api":
        import anthropic  # só exigido no backend api
        client = anthropic.Anthropic(timeout=TIMEOUT, max_retries=2)
        ask = lambda *a: ask_api(client, *a)
    elif args.backend == "codex-cli":
        ask = ask_codex
    elif args.backend == "agy":
        ask = ask_agy
    elif args.backend == "deepseek-api":
        ask = ask_deepseek
    else:
        ask = ask_cli
    system = ((SKILL_DIR / "SKILL.md").read_text()
              + "\n\n---\n\n# Referência: references/guia-tributario-e-protecao.md\n\n"
              + (SKILL_DIR / "references" / "guia-tributario-e-protecao.md").read_text())

    signature = hashlib.sha256(json.dumps([
        args.backend, args.model, args.judge, args.effort, cases, system,
        Path(__file__).read_text(),
    ], ensure_ascii=False, sort_keys=True).encode()).hexdigest()
    args.out.mkdir(parents=True, exist_ok=True)
    with (args.out / ".eval.lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            ap.error("já há uma execução neste diretório de saída")
        return execute(ask, cases, system, args, signature)


def atomic_json(path, data):
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                     delete=False) as tmp:
        temp_path = Path(tmp.name)
        try:
            json.dump(data, tmp, ensure_ascii=False)
            tmp.flush()
            os.fsync(tmp.fileno())
            os.replace(temp_path, path)
        finally:
            temp_path.unlink(missing_ok=True)


def execute(ask, cases, system, args, signature):
    checkpoint = args.out / f".eval-{signature}.json"
    state = json.loads(checkpoint.read_text()) if checkpoint.exists() and not args.fresh else {}
    results = state.get("results", {})
    pending = [case for case in cases if results.get(case["id"], {}).get("verdict") not in {"PASS", "FAIL"}]
    print(f"Executando {len(pending)}/{len(cases)} casos | backend={args.backend} | model={args.model} | "
          f"judge={args.judge} | jobs={args.jobs}", flush=True)
    # Respostas são gravadas em arquivos distintos pelos workers. Só a thread principal grava resultados.
    answer_dir = args.out / f".eval-{signature}-answers"
    answer_dir.mkdir(exist_ok=True)
    if args.fresh:
        checkpoint.unlink(missing_ok=True)
        for case in cases:
            (answer_dir / f"{case['id']}.json").unlink(missing_ok=True)

    def save_answer(case_id, answer):
        atomic_json(answer_dir / f"{case_id}.json", answer)

    def evaluate(case):
        path = answer_dir / f"{case['id']}.json"
        saved = json.loads(path.read_text()) if path.exists() else ""
        return run_case(ask, case, system, args, saved, save_answer)

    aborted, streak = None, 0
    done = len(cases) - len(pending)
    pool = ThreadPoolExecutor(max_workers=args.jobs)
    futures = [pool.submit(evaluate, case) for case in pending]
    try:
        for fut in as_completed(futures):
            result = fut.result()
            results[result["id"]] = result
            atomic_json(checkpoint, {"results": results})
            done += 1
            streak = streak + 1 if result["verdict"] == "ERROR" else 0
            print(f"[{done:>2}/{len(cases)}] {result['id']:>5}  {result['verdict']:<5}  "
                  f"{result['reason'][:110]}", flush=True)
            if streak >= MAX_CONSECUTIVE_ERRORS:
                aborted = f"{streak} ERROR seguidos, provável limite de uso, login ou rede"
                break
    except KeyboardInterrupt:
        aborted = "interrompida pelo usuário"
    finally:
        pool.shutdown(wait=False, cancel_futures=True)
    ordered = [results[c["id"]] for c in cases if c["id"] in results]
    incomplete = aborted or ("casos com ERROR pendentes" if any(r["verdict"] == "ERROR" for r in ordered) else None)
    meta, report_path = write_report(ordered, args, args.out, incomplete)
    print(f"\nPlacar: {meta['score']} · relatório em {report_path}", flush=True)
    if incomplete:
        print("Repita o comando com o mesmo --out para retomar.", flush=True)
    if aborted:
        os._exit(2)  # encerra antes de liberar o lock, inclusive com chamadas em andamento
    if incomplete:
        return 1
    checkpoint.unlink(missing_ok=True)
    for case in cases:
        (answer_dir / f"{case['id']}.json").unlink(missing_ok=True)
    answer_dir.rmdir()
    return 0 if all(r["verdict"] == "PASS" for r in ordered) else 1


if __name__ == "__main__":
    sys.exit(main())
