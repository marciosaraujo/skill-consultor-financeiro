#!/usr/bin/env python3
"""Sincroniza a skill consultor-financeiro do repositório local para o harness do usuário."""

from __future__ import annotations

import argparse
import difflib
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_SRC = REPO_ROOT / "skills" / "consultor-financeiro"
DEFAULT_LOCAL_LINE_FILE = (
    Path.home() / ".config" / "consultor-financeiro" / "local-portfolio-line.md"
)
PLACEHOLDER_PREFIX = "- **Carteira Pessoal (Fora do Repositório):**"

HARNESS_DESTS: dict[str, Path] = {
    "antigravity": Path.home() / ".agents" / "skills" / "consultor-financeiro",
    "codex": Path.home() / ".agents" / "skills" / "consultor-financeiro",
    "claude": Path.home() / ".claude" / "skills" / "consultor-financeiro",
    "cursor": Path.home() / ".cursor" / "skills" / "consultor-financeiro",
    "gemini": Path.home() / ".gemini" / "skills" / "consultor-financeiro",
}

IGNORED_NAMES = {".DS_Store"}


def extract_version(skill_md_text: str) -> str:
    """Extrai metadata.version do frontmatter de SKILL.md."""
    match = re.search(r'^\s*version:\s*"([^"]+)"', skill_md_text, flags=re.MULTILINE)
    return match.group(1) if match else "desconhecida"


def load_local_line(
    portfolio_line_file: str | None,
    no_local_line: bool,
) -> tuple[str | None, Path | None]:
    """Carrega a primeira linha não vazia do arquivo de linha privada local, se ativo."""
    if no_local_line:
        return None, None

    if portfolio_line_file is not None:
        line_path = Path(portfolio_line_file).expanduser()
        if not line_path.is_file():
            raise FileNotFoundError(
                f"Arquivo de linha local não encontrado: {line_path}"
            )
    else:
        line_path = DEFAULT_LOCAL_LINE_FILE
        if not line_path.is_file():
            return None, None

    raw = line_path.read_text(encoding="utf-8")
    for candidate in raw.splitlines():
        cleaned = candidate.strip("\r\n")
        if cleaned.strip():
            return cleaned, line_path

    raise ValueError(f"Arquivo de linha local está vazio: {line_path}")


def apply_local_line(skill_md_text: str, local_line: str) -> str:
    """Substitui a linha placeholder de carteira pessoal em memória, preservando quebras de linha."""
    lines = skill_md_text.splitlines(keepends=True)
    matches = [
        idx for idx, line in enumerate(lines) if line.startswith(PLACEHOLDER_PREFIX)
    ]
    if len(matches) != 1:
        raise ValueError(
            f"Esperava exatamente 1 linha começando com {PLACEHOLDER_PREFIX!r} "
            f"em SKILL.md, mas encontrei {len(matches)}."
        )

    idx = matches[0]
    original = lines[idx]
    newline = ""
    if original.endswith("\r\n"):
        newline = "\r\n"
    elif original.endswith("\n"):
        newline = "\n"

    lines[idx] = f"{local_line}{newline}"
    return "".join(lines)


def build_expected_files(local_line: str | None) -> tuple[dict[Path, bytes], str]:
    """Constrói o mapa relativo -> bytes esperados no destino sem alterar o repositório."""
    if not SKILL_SRC.is_dir():
        raise FileNotFoundError(f"Diretório de origem não encontrado: {SKILL_SRC}")

    expected: dict[Path, bytes] = {}
    version = "desconhecida"

    for src_path in sorted(SKILL_SRC.rglob("*")):
        if not src_path.is_file() or src_path.name in IGNORED_NAMES:
            continue
        rel_path = src_path.relative_to(SKILL_SRC)
        if rel_path == Path("SKILL.md"):
            text = src_path.read_text(encoding="utf-8")
            version = extract_version(text)
            if local_line is not None:
                text = apply_local_line(text, local_line)
            expected[rel_path] = text.encode("utf-8")
        else:
            expected[rel_path] = src_path.read_bytes()

    if Path("SKILL.md") not in expected:
        raise FileNotFoundError(f"SKILL.md não encontrado em {SKILL_SRC}")

    return expected, version


def collect_dest_files(dest_dir: Path) -> dict[Path, bytes]:
    """Lê todos os arquivos existentes no destino, ignorando arquivos de sistema."""
    existing: dict[Path, bytes] = {}
    if not dest_dir.exists():
        return existing

    for path in sorted(dest_dir.rglob("*")):
        if not path.is_file() or path.name in IGNORED_NAMES:
            continue
        existing[path.relative_to(dest_dir)] = path.read_bytes()
    return existing


def compare_trees(
    expected: dict[Path, bytes],
    existing: dict[Path, bytes],
) -> tuple[list[Path], list[Path], list[Path]]:
    """Retorna (faltando, modificados, obsoletos)."""
    missing = [rel for rel in expected if rel not in existing]
    modified = [
        rel for rel, data in expected.items() if rel in existing and existing[rel] != data
    ]
    obsolete = [rel for rel in existing if rel not in expected]
    return missing, modified, obsolete


def print_diff_summary(
    expected: dict[Path, bytes],
    existing: dict[Path, bytes],
    missing: list[Path],
    modified: list[Path],
    obsolete: list[Path],
) -> None:
    """Imprime um resumo objetivo das diferenças entre o esperado e o destino."""
    for rel in missing:
        print(f"  + faltando: {rel.as_posix()}")
    for rel in obsolete:
        print(f"  - obsoleto: {rel.as_posix()}")
    for rel in modified:
        print(f"  ~ modificado: {rel.as_posix()}")
        try:
            old_lines = existing[rel].decode("utf-8").splitlines()
            new_lines = expected[rel].decode("utf-8").splitlines()
            diff_lines = list(
                difflib.unified_diff(
                    old_lines,
                    new_lines,
                    fromfile=f"local/{rel.as_posix()}",
                    tofile=f"repo/{rel.as_posix()}",
                    n=1,
                    lineterm="",
                )
            )
            for line in diff_lines[:20]:
                print(f"    {line}")
            if len(diff_lines) > 20:
                print(f"    ... (+{len(diff_lines) - 20} linhas)")
        except UnicodeDecodeError:
            print("    (arquivo binário diferente)")


def prune_empty_dirs(root: Path) -> None:
    """Remove subdiretórios vazios dentro do destino após limpar arquivos obsoletos."""
    if not root.is_dir():
        return
    for path in sorted(root.rglob("*"), reverse=True):
        if path.is_dir():
            try:
                next(path.iterdir())
            except StopIteration:
                path.rmdir()


def sync_files(
    dest_dir: Path,
    expected: dict[Path, bytes],
    obsolete: list[Path],
) -> None:
    """Grava os arquivos esperados no destino e remove arquivos obsoletos."""
    dest_dir.mkdir(parents=True, exist_ok=True)

    for rel in obsolete:
        target = dest_dir / rel
        if target.exists():
            target.unlink()

    for rel, data in expected.items():
        target = dest_dir / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)

    prune_empty_dirs(dest_dir)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Sincroniza a skill consultor-financeiro do clone local para o diretório "
            "do harness escolhido, aplicando opcionalmente uma linha privada local."
        )
    )
    parser.add_argument(
        "--harness",
        choices=sorted(HARNESS_DESTS),
        default="antigravity",
        help="Harness de destino (padrão: antigravity).",
    )
    parser.add_argument(
        "--dest",
        help="Caminho personalizado de destino (sobrescreve --harness).",
    )
    parser.add_argument(
        "--portfolio-line-file",
        help=(
            "Arquivo externo contendo a linha privada da carteira pessoal. "
            f"Padrão automático se existir: {DEFAULT_LOCAL_LINE_FILE}"
        ),
    )
    parser.add_argument(
        "--no-local-line",
        action="store_true",
        help="Ignora o arquivo de linha privada local mesmo se existir.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Apenas verifica se o destino está sincronizado (exit 0 = em dia, 1 = defasado).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    dest_dir = (
        Path(args.dest).expanduser() if args.dest else HARNESS_DESTS[args.harness]
    )

    try:
        local_line, line_path = load_local_line(
            args.portfolio_line_file, args.no_local_line
        )
        expected, version = build_expected_files(local_line)
    except (FileNotFoundError, ValueError) as exc:
        print(f"ERRO: {exc}", file=sys.stderr)
        return 2

    existing = collect_dest_files(dest_dir)
    missing, modified, obsolete = compare_trees(expected, existing)
    in_sync = not (missing or modified or obsolete)

    local_line_status = (
        f"ativa ({line_path})" if line_path is not None else "inativa (cópia exata do repo)"
    )

    if args.check:
        if in_sync:
            print(
                f"IN SYNC: v{version} em {dest_dir} | linha privada: {local_line_status}"
            )
            return 0
        print(
            f"OUT OF SYNC: esperado v{version} em {dest_dir} | linha privada: {local_line_status}"
        )
        print_diff_summary(expected, existing, missing, modified, obsolete)
        return 1

    sync_files(dest_dir, expected, obsolete)
    post_existing = collect_dest_files(dest_dir)
    post_missing, post_modified, post_obsolete = compare_trees(expected, post_existing)
    if post_missing or post_modified or post_obsolete:
        print("ERRO: verificação pós-sync encontrou divergências.", file=sys.stderr)
        print_diff_summary(
            expected, post_existing, post_missing, post_modified, post_obsolete
        )
        return 2

    print(
        f"OK: v{version} sincronizada para {dest_dir} "
        f"({len(expected)} arquivos) | linha privada: {local_line_status}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
