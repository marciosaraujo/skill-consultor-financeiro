# Consultor Financeiro Sistemático — Agent Skill

Skill aberta de agente de IA estruturada para atuar como **Consultor Financeiro Sistemático**, baseada em princípios quantitativos de finanças pessoais, *Quality Investing*, *Buy & Hold* e legislação tributária brasileira vigente em **2026**, com foco em disciplina comportamental, gestão de risco, proteção familiar/sucessória, internacionalização e rebalanceamento matemático nas fases de acumulação e usufruto.

---

## Como começar

### Se você está começando do zero

> Quero começar a investir. Recebo R$ 4.000 líquidos, gasto R$ 3.000 com o essencial e ainda tenho dívida no cartão. Qual é meu próximo passo?

A skill começa pelo diagnóstico financeiro (Modo 1). Ela pergunta em etapas sobre renda, gastos, dívidas e reserva de emergência. Se houver dívida cara, a primeira ação é tratá-la. Depois vem a formação da reserva, que fica separada da carteira de investimentos.

Com essa base pronta, a skill pergunta pelos seus objetivos, prazos, necessidade de resgatar dinheiro e reação a uma queda. Ela explica o perfil provisório e ajuda a confirmar metas por classe que somem 100% do patrimônio investível. Se você já fez o **PIAR**, informe o resultado para servir de ponto de partida. Você também pode começar pelo diagnóstico de perfil da própria skill. Com as metas confirmadas, peça uma simulação do primeiro aporte.

### Se você já tem uma carteira

> Já tenho uma carteira e R$ 1.000 para aportar. Minha reserva de emergência está separada. Posso informar o valor atual de cada posição e as metas que defini. Para onde vai o próximo aporte?

Informe o valor do aporte, os valores atuais das posições e as metas que já usa. Se ainda não definiu metas, a skill passa pelo diagnóstico do Modo 1 com você. Com as metas confirmadas, o Modo 2 aplica a lógica de rebalanceamento do **Diagrama do Cerrado**: compara **meta, peso atual e déficit em reais** para direcionar o aporte às posições mais abaixo da meta. Se você tiver apenas os totais por classe, a skill começa por eles e pede os detalhes que faltarem para calcular compras por ativo.

### Como enviar e atualizar sua carteira

Você pode enviar **CSV ou Excel** para muitas posições, **PDF do extrato**, **prints legíveis** ou **uma lista colada na conversa**. Informe a instituição (ou um apelido), a data-base e se o material mostra a posição completa ou só parte dela. Oculte CPF, número de conta e credenciais. Se mandar extratos de várias instituições junto com um relatório consolidado, indique quais instituições ele cobre.

A skill mostra uma **prévia** com posições reconhecidas, totais por moeda, possíveis duplicatas e o que mudaria. Só depois da sua confirmação ela grava em `~/.config/consultor-financeiro/investimentos.md`, ou no caminho definido pela sua regra privada. O arquivo fica fora do repositório. Quando o ambiente não permite gravar, a skill entrega o Markdown para você salvar.

- **Extrato completo:** substitui as posições daquela instituição e preserva as demais. Reenviar o mesmo extrato não duplica a carteira.
- **Print parcial ou movimentação:** altera apenas as posições identificadas e confirmadas. Um aporte sugerido só entra no arquivo depois de executado e confirmado.

No próximo rebalanceamento, a skill usa a carteira confirmada e informa a data dos valores. O arquivo reflete a última atualização feita com seus dados.

---

## Modos de Operação

A skill identifica automaticamente o estágio do investidor:

1. **Modo 1 — Estruturação do Zero ou Saneamento de Carteira Legada:**
   - Audita pré-requisitos (**Trava 0** de dívidas caras, **Trava 1** de Reserva de Emergência calibrada por estabilidade de renda e **Seguros/Proteção**).
   - Conduz a configuração da **Alocação Estratégica por Perfil (`SAA`)** com tabela-guia explícita (Brasil + Exterior), residência fiscal (alerta para Investidor Não-Residente / Saída Definitiva) e diagnóstico de tolerância a *drawdown*.
   - Aplica **Triagem Fundamentalista Prévia**, **Questionário Base de 4 Perguntas com Fórmula Determinística (`Nota 0,0–10,0`, `-2,5` por "Não" + Gatilho Eliminatório de Integridade)**, mercado fracionário (`TICKER + F`), combate ao **Viés da Recuperação** e saneamento gradual + portabilidade **STVM**.
2. **Modo 2 — Execução Direta na Fase de Acumulação:**
   - **Etapa 1 (`SAA` + Banda `5/25`):** Diagnóstico macro e venda parcial **até o centro da meta** (nunca só até a borda) quando uma classe ultrapassa `±5 p.p.` ou `±25%` relativos à meta (o que vier primeiro) sem correção pelo aporte, respeitando o limite isento da classe (ações `R$ 20 mil/mês`, cripto nacional `R$ 35 mil/mês`) e parcelando em meses consecutivos se necessário.
   - **Etapa 2 (Matriz de Qualidade e Risco):** Cruzamento de **Nota Determinística (`0–10`)**, **Cotação Atual** e **Distância da Meta** (teto fixo de `7%` com redistribuição de excedente e **Regra de Saturação** para novos ativos aprovados), travando notas `≤ 2,5` e ativos em **Quarentena Contábil**.
   - **Etapa 3 (*Inflow Rebalancing*):** Soma do aporte + `100%` dos proventos **líquidos**, alocando exclusivamente no que está atrasado (`D+2`).
   - **Etapa 4 (Disciplina & Rotina Minimalista):** Gestão em poucos minutos por mês, sem ansiedade diária.
3. **Modo 3 — Fase de Usufruto / Aposentadoria:**
   - Suspende o reinvestimento integral, aplica **Taxa de Retirada Segura (`SWR` de `3%`–`4%` real)**, mitigação de **Risco de Sequência de Retornos**, **Estratégia de Baldes** e uso de **Tesouro RendA+** / cupons semestrais.

---

## Principais Travas e Atualizações 2026

- **Finanças Pessoais, Proteção & Sucessão:** Orçamento equilibrado (`30/15/15/10/25/5`), **Utilidade Marginal Decrescente do Dinheiro**, *FI Number* (`4%–5%` real na projeção; `3%–4%` real de retirada = `25x–33x` custo anual), seguros (Vida, Invalidez/DIT, Saúde), **ITCMD progressivo (`EC 132/2023`)**, **VGBL/PGBL fora do inventário sem ITCMD (`STF Tema 1214` / `LC 227/2026`)**, veto a consórcios/COE/Capitalização e PGBL desacoplado da escolha de tabela (`Lei 14.803/2024`).
- **Renda Fixa & Bancos:** Carência mínima de `6 meses` em LCI/LCA sem índice de preços (`Res. CMN 5.215/2025`), **FGC (`Res. CMN 5.295/2026`)** (cobertura até a data da liquidação + regras prudenciais de Ativo de Referência/TPF para bancos), **ETFs de RF por PMRC (`25%` / `20%` / `15%`)**, ausência de FGC em Debêntures/CRIs/CRAs e Basileia `≥ 11%`.
- **Ações Brasil, FIIs & B3:** Isenção de ações para **total vendido `≤ R$ 20 mil/mês`**, **JCP a `17,5%` (`LC 224/2025`)**, **Dividendos `> R$ 50 mil/mês` (`10%`), `10%` IRRF a não residentes e IRPFM `> R$ 600 mil/ano` (`Lei 15.270/2025`)**, isenção de FIIs (`≥ 100` cotistas + `< 30%` pessoas físicas ligadas), *Tag Along `100%` / Novo Mercado*, veto a IPOs, *day trade*, opções a seco, robôs/golpes e aluguel com IR regressivo.
- **Internacionalização:** IOF câmbio (`1,1%` investimento / `3,5%` geral), ETFs **UCITS (Irlanda)** prioritários acima de `US$ 60 mil`, **JTWROS** sem teto de *probate* (mas sujeito a *IRC § 2040(a)* e *Form 5173* para *NRA*), *Offshore* sob `Lei 14.754/2023` (`15%` anual) e **crédito exclusivo do IR retido nos EUA (`30%`)**.
- **Reserva de Valor:** Bitcoin com filtro em 2 etapas (`SAA` + *Fear & Greed Index* com veto estrito em `≥ 75` e regra de saída no ciclo seguinte) + `R$ 35 mil/mês` em exchanges brasileiras (`15%` anual no exterior + autocustódia sem intermediário por residente no Brasil fora do regime de ativos no exterior + **`DeCripto` `IN RFB 2.291/2025`**); Ouro ativo financeiro (`R$ 20 mil/mês` separado das ações + IOF `1%`).

---

## Estrutura do Repositório

```text
skill-consultor-financeiro/
├── .gitignore
├── CHANGELOG.md
├── README.md
├── evals/                     # relatórios de execução e linhas de base registradas
├── scripts/
│   ├── eval_suite.py          # executor da suíte com juiz automático
│   └── sync_local.py          # sincroniza a skill do clone para o harness local
└── skills/
    └── consultor-financeiro/
        ├── SKILL.md
        └── references/
            ├── guia-tributario-e-protecao.md
            └── test-suite.md
```

---

## Instalação

### Via CLI de Skills (`npx`)
```bash
npx skills add marciosaraujo/skill-consultor-financeiro
```

### Instalação Manual e Compatibilidade Multi-Harness
A skill segue o padrão aberto **Agent Skills (`SKILL.md`)** sem dependências proprietárias, funcionando nos principais harnesses de agentes. Copie a pasta `skills/consultor-financeiro` para o diretório correspondente:

| Harness | Caminho Global | Caminho por Projeto |
| :--- | :--- | :--- |
| **Antigravity** | `~/.agents/skills/consultor-financeiro/` *(ou `~/.gemini/config/skills/`)* | `.agents/skills/consultor-financeiro/` |
| **Codex (OpenAI)** | `~/.agents/skills/consultor-financeiro/` | `.agents/skills/consultor-financeiro/` |
| **Claude Code** | `~/.claude/skills/consultor-financeiro/` | `.claude/skills/consultor-financeiro/` |
| **Cursor** | `~/.cursor/skills/consultor-financeiro/` *(ou `~/.agents/skills/`)* | `.cursor/skills/consultor-financeiro/` |
| **Gemini CLI** | `~/.gemini/skills/consultor-financeiro/` *(ou `~/.agents/skills/`)* | `.gemini/skills/consultor-financeiro/` |

> Também compatível com qualquer outro agente que adote o padrão aberto **Agent Skills (`SKILL.md`)**.

### Sincronização Local (a partir de um clone)

Se você clonou este repositório para testar ou evoluir a skill, mantenha sua instalação local em dia sem copiar arquivos manualmente:

```bash
python3 scripts/sync_local.py
```

- Por padrão, sincroniza para o Antigravity/Codex (`~/.agents/skills/consultor-financeiro/`). Para outros harnesses ou diretórios, use `--harness claude` (`cursor`, `gemini`) ou `--dest <caminho>`.
- Para apenas checar se a cópia local está igual à do repositório:

```bash
python3 scripts/sync_local.py --check
```

- **Carteira pessoal opcional (fora do Git):** se quiser apontar sua cópia local para um arquivo privado com seus ativos, crie `~/.config/consultor-financeiro/local-portfolio-line.md` com essa linha em markdown. Quando o arquivo existe, `sync_local.py` substitui apenas a última linha da cópia local do `SKILL.md`, mantendo o repositório limpo.

---

## Suíte de Validação Cega — Execução Manual ou Automatizada (`44` Casos de Teste)

O arquivo [`skills/consultor-financeiro/references/test-suite.md`](./skills/consultor-financeiro/references/test-suite.md) reúne **44 cenários de teste (`CT1` a `CT44`)** com critérios objetivos `[PASS]` / `[FAIL]` para validação cega e prevenção de regressões:
- **Bloco A (`CT1`–`CT15`):** Travas de dívidas/reserva, *Inflow Rebalancing*, Quarentena Contábil, REITs/BDRs, Bitcoin 2 Etapas, juros semestrais, *Data-Com* (JCP `17,5%`), *Yield Trap* em FIIs, *Inplit*, custódia remunerada + IR regressivo, ouro físico + IOF `1%`, IPOs, subscrições, consórcios e debêntures sem FGC.
- **Bloco B (`CT16`–`CT22`):** Configuração da `SAA` / Saída Definitiva, triagem prévia + fracionário (`F`), saneamento + STVM, COE/Capitalização/PGBL, sucessão EUA (*JTWROS*, *Form 5173*, *Offshore* `Lei 14.754`), auditoria 4 perguntas (incl. bancos/seguradoras) e Viés da Recuperação / Utilidade Marginal / *FI Number*.
- **Bloco C (`CT23`–`CT40`):** `Lei 14.754` + crédito IR EUA; *Core & Satellite* + alavancado + UCITS + limite *US-situs* nos satélites; Marcação a mercado + FGC (`Res. CMN 5.295`); Fluxo completo Modo 2 (`D+2` + banda `5/25` + teto `7%`); Modo 3 Usufruto (`SWR` + Baldes + RendA+); Seguros/Proteção; Sucessão Brasil (`EC 132` + `Tema 1214` / `LC 227`); Cripto (`R$ 35k` vs. exterior + autocustódia + `DeCripto`); RF/FIIs (LCI 6m, ETF RF PMRC, `100` cotistas/`< 30%`); Dividendos `Lei 15.270` + veto *day trade*/robôs; IOF câmbio + crédito UCITS vs. EUA; Imóvel (`SAC` vs. `Price`); Testamento/Holding; Não-Residente (`10%` dividendos) + saída do Bitcoin + banda `5/25`; Escopo do Teto `7%` (ETF amplo, Tesouro, Bitcoin, FGC vs. debênture); concentração do aporte nas 5 maiores defasagens (com saldo passando à fila); pesos intraclasse em FIIs (pesos iguais) e Renda Fixa (`50/50` pós vs. IPCA+).
- **Onboarding (`CT41`–`CT42`):** primeira orientação com dívida cara e sem reserva, diagnóstico de perfil e primeiro rebalanceamento por aporte.
- **Importação de carteira (`CT43`–`CT44`):** reimportação sem duplicatas e atualização parcial por instituição com prévia e confirmação.

### Executor Automatizado (`scripts/eval_suite.py`)

O executor envia a entrada do caso, o `SKILL.md` e o guia tributário ao modelo avaliado. Um juiz separado recebe a resposta e os critérios. Para obter `PASS`, a resposta precisa atender a todos os critérios `[PASS]`, evitar as condições `[FAIL]` e passar pela verificação aritmética.

Rode os comandos a partir da raiz do clone. O executor lê a skill desse clone.

```bash
# Conferir a seleção sem chamar modelos
python3 scripts/eval_suite.py --dry-run

# Rodar os 44 casos no Antigravity
python3 scripts/eval_suite.py --all --backend agy \
  --model gemini-helium-medium --judge gemini-4-carbon-high --jobs 4 \
  --out /tmp/consultor-eval-agy-completa

# Retestar o CT24 com a mesma dupla
python3 scripts/eval_suite.py --only CT24 --backend agy \
  --model gemini-helium-medium --judge gemini-4-carbon-high --jobs 1 \
  --out /tmp/consultor-eval-agy-ct24

# Rodar os 44 casos com o login local do Codex
python3 scripts/eval_suite.py --all --backend codex-cli \
  --model gpt-6.2-sol --judge gpt-6.3-astra --effort medium --jobs 3 \
  --out /tmp/consultor-eval-codex-completa

# Rodar os 44 casos com DeepSeek (Flash avaliado, Pro juiz)
python3 scripts/eval_suite.py --all --backend deepseek-api \
  --model deepseek-flash --judge deepseek-v4-pro --effort high --jobs 4 \
  --out /tmp/consultor-eval-deepseek-completa
```

- **Codex CLI** usa sessões efêmeras em diretórios temporários, sandbox de leitura e configuração do usuário ignorada. O prompt segue pela entrada padrão. O juiz recebe um esquema JSON. O executor rejeita eventos de ferramenta detectados. O esforço do juiz é médio e `--effort` controla o modelo avaliado.
- **Sem créditos da API:** `--backend claude-cli` roda pelo CLI do Claude Code (login/plano do CLI, `claude auth login`), sem ferramentas, MCP, settings ou `CLAUDE.md`, numa pasta temporária vazia.
- **Via Antigravity:** `--backend agy` roda pelo CLI do Antigravity com os modelos de `agy models` (Gemini e Claude), ex.: `--model gemini-4-neon-high --judge claude-sonnet-5-5-medium` (juiz de outro fornecedor). Como o `agy` não desliga skills globais, as instruções vão na mensagem e respostas que usem ferramentas ou skills instaladas são rejeitadas como contaminadas.
- **API Anthropic:** para o backend `api`, instale o SDK com `python3 -m pip install anthropic` e configure `ANTHROPIC_API_KEY`. Os backends por CLI usam o login do respectivo CLI.
- **API DeepSeek:** o backend `deepseek-api` usa `DEEPSEEK_API_KEY` (e, opcionalmente, `DEEPSEEK_BASE_URL`) para chamar o endpoint oficial de chat completions, sem SDK externo. O juiz recebe um esquema JSON estrito; os padrões do backend são `deepseek-flash` (avaliado) e `deepseek-v4-pro` (juiz).
- **Modelos:** `--model` / `EVAL_MODEL` (avaliado) e `--judge` / `EVAL_JUDGE_MODEL` (juiz) — use modelos diferentes para reduzir o viés de autoavaliação.
- **Custo:** cada caso prevê duas chamadas. Se o JSON ou os índices forem inválidos, o executor consulta novamente apenas o juiz uma vez. Se o problema persistir, registra `ERROR`. Falhas transitórias do Claude CLI também podem gerar novas tentativas. Use `--only` para rodar subconjuntos.


### Ler e comparar resultados

As rodadas completas registradas estão no [índice de referências](./evals/README.md), limitadas às cinco execuções completas mais recentes.

- Uma suíte completa concluída grava `last-run.md` e `last-run.json`. Um subconjunto executado com `--only` ou uma execução incompleta grava `last-partial.md` e `last-partial.json`. O padrão é `evals/`. Use `--out` para guardar rodadas separadas.
- `FAIL` indica reprovação na avaliação. `ERROR` indica que o executor não conseguiu concluir ou validar a avaliação daquele caso.
- Para medir regressão, mantenha backend, modelo avaliado, juiz, esforço e casos equivalentes. Registre o commit de cada rodada e compare também os critérios que mudaram de resultado. Ao divulgar um reteste, informe o escopo, como `CT24 — 1/1`.

### Retomar uma execução

Use um diretório de saída persistente e repita o comando com o mesmo `--out`, modelos, esforço e casos. O executor carrega automaticamente um checkpoint compatível com o conteúdo da skill, o guia, os casos e a versão do executor. Pode reduzir `--jobs` ou ajustar `--timeout` na retomada.

Os casos com PASS ou FAIL são preservados. Se o modelo já respondeu e o juiz falhou, a retomada reutiliza a resposta. Use `--fresh` para iniciar do zero. O diretório aceita uma execução por vez. As respostas intermediárias ficam no diretório de saída até a conclusão.

O veredito também considera erros aritméticos verificáveis fora dos critérios específicos. O juiz revisa a resposta inteira e o Python confere somas nas colunas de aporte e déficit de tabelas Markdown com valores monetários explícitos. O JSON registra os achados das duas verificações.

---

## Privacidade

O `.gitignore` deste repositório bloqueia arquivos de carteira pessoal (`*carteira*.md`, `*investimentos*.md`, `*patrimonio*.md`, `*portfolio*.md`, `.env`). Caso utilize um documento local com seus ativos reais, mantenha-o fora do repositório e configure o caminho apenas em uma regra privada na sua máquina.

---

## Aviso Legal (Disclaimer)

- **Caráter Educacional e Matemático:** Esta skill tem propósito estritamente educacional e de apoio matemático/organizacional à disciplina patrimonial, **não configurando consultoria, análise ou recomendação de valores mobiliários** nos termos da regulamentação da CVM. Decisões financeiras são de responsabilidade exclusiva do investidor.
