# Consultor Financeiro Sistemático — Agent Skill

Skill aberta de agente de IA estruturada para atuar como **Consultor Financeiro Sistemático**, baseada em princípios quantitativos de finanças pessoais, *Quality Investing* e *Buy & Hold*, com foco em disciplina comportamental, gestão de risco, eficiência tributária, internacionalização e rebalanceamento matemático de carteiras (**Alocação Estratégica por Perfil — `SAA`**, **Matriz de Qualidade e Risco** e **Rebalanceamento Passivo por Aporte — *Inflow Rebalancing***).

---

## Modos de Operação

A skill identifica automaticamente o estágio do investidor:

1. **Modo 1 — Estruturação do Zero ou Saneamento de Carteira Legada:**
   - Audita pré-requisitos (**Trava 0** de dívidas caras e **Trava 1** de Reserva de Emergência de 6–12 meses isolada fora da `SAA`).
   - Conduz a configuração prática da **Alocação Estratégica (`SAA`)** (idade, renda, patrimônio, residência fiscal com alerta para Investidor Não-Residente / Saída Definitiva, diagnóstico de tolerância a *drawdown* e calibração manual da zona de conforto antes de travar as **Metas-Alvo por Classe**).
   - Aplica a **Triagem Fundamentalista Prévia** (lucratividade e solvência), o **Questionário Base de 4 Perguntas** (`Score 0–10` com penalização assimétrica), uso de mercado fracionário (`TICKER + F`), combate ao **Viés da Recuperação** e saneamento gradual sem giro emocional + portabilidade gratuita de custódia (**STVM**).
2. **Modo 2 — Execução Direta do Aporte Mensal:**
   - **Etapa 1 (`SAA`):** Diagnóstico macro das classes deficitárias e superavitárias (sem somar Reserva/Giro).
   - **Etapa 2 (Matriz de Qualidade e Risco):** Cruzamento das 3 variáveis (**Nota `0–10`**, **Cotação Atual** e **Distância da Meta**), travando notas `0–2` e ativos em **Quarentena Contábil**.
   - **Etapa 3 (*Inflow Rebalancing*):** Soma do aporte + `100%` dos proventos, alocando exclusivamente no que está atrasado e respeitando caixa por corretora (`D+2`).
   - **Etapa 4 (Disciplina & Rotina Minimalista):** Veredito objetivo mantendo estabilidade anual das metas e gestão em poucos minutos por mês, sem ansiedade diária de tela.

---

## Principais Travas e Cobertura

- **Finanças Pessoais & Crédito:** Orçamento equilibrado em 6 bolsos (`30/15/15/10/25/5`), **Utilidade Marginal Decrescente do Dinheiro** contra privação extrema, **Patrimônio de Independência Financeira (*FI Number*)** com projeção real `≤ 8%` a.a., veto a consórcios (*"sem juros"*), amortização de financiamentos sempre reduzindo o prazo, veto a COE/Capitalização e regras de PGBL vs. Declaração Simplificada.
- **Renda Fixa & Bancos:** Veto a juros semestrais na fase de acumulação, teto do FGC (`R$ 250 mil` por conglomerado considerando principal + juros futuros / `R$ 1 milhão` a cada 4 anos), Basileia (`≥ 11%`), Imobilização (`≤ 50%`), alerta de ausência de FGC em Debêntures/CRIs/CRAs e realização tática de marcação a mercado.
- **Ações Brasil, FIIs & B3:** Veto absoluto a IPOs (mínimo 5 anos auditados), filtros setoriais eliminatórios (Varejo, Aéreas, Proteína Animal), Questionário Base de 4 Perguntas, Protocolo de Quarentena Contábil (4 e 8 trimestres), veto a caça a dividendos na *Data-Com*, alerta de *Inplit*, custódia remunerada (`≥ 70%` ao doador), regras de subscrição, *Yield Traps* em FIIs, veto a FOFs, combate ao Viés da Recuperação no saneamento e isenção de `R$ 20 mil/mês` em ações.
- **Internacionalização:** Dolarização direta (após `~R$ 100 mil`), veto a BDRs/ETFs alavancados e *stock picking* de REITs (`VNQ`/`VNQI`), *Core & Satellite*, ETFs Irlandeses (**UCITS**), distinção entre **JTWROS** (*probate* até `US$ 250 mil`) e **Estate Tax** (`> US$ 60 mil`), e **Lei `14.754/2023`** (`15%` anual + *Tax-Loss Harvesting*).
- **Reserva de Valor:** Bitcoin cruzando alocação + *Fear & Greed Index* + *Cold Wallet*; Ouro (`IAU`, `GOLD11`, isenção de `R$ 20 mil/mês` em barras certificadas de ouro ativo financeiro e veto a joias).

---

## Estrutura do Repositório

```text
skill-consultor-financeiro/
├── .gitignore
├── README.md
└── skills/
    └── consultor-financeiro/
        ├── SKILL.md
        └── references/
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

---

## Suíte de Validação Automatizada (`22` Casos de Teste)

O arquivo [`skills/consultor-financeiro/references/test-suite.md`](./skills/consultor-financeiro/references/test-suite.md) reúne **22 cenários de estresse (`CT1` a `CT22`)** com critérios objetivos `[PASS]` / `[FAIL]` para validação cega e prevenção de regressões:
- **Bloco A (`CT1`–`CT15`):** Travas de dívidas/reserva, *Inflow Rebalancing*, Quarentena Contábil, REITs/BDRs, Bitcoin *Fear & Greed*, juros semestrais, *Data-Com*, *Yield Trap* em FIIs, *Inplit*, custódia remunerada, ouro físico, IPOs, subscrições, consórcios e debêntures sem FGC.
- **Bloco B (`CT16`–`CT22`):** Configuração da `SAA` / Saída Definitiva, triagem fundamentalista prévia + fracionário (`F`), saneamento de carteira legada + portabilidade STVM, COE/Capitalização/PGBL, sucessão internacional (*JTWROS* vs. *Estate Tax*), auditoria pelo Questionário de 4 Perguntas e Viés da Recuperação / Utilidade Marginal / Rotina Minimalista.

---

## Privacidade

O `.gitignore` deste repositório bloqueia arquivos de carteira pessoal (`*carteira*.md`, `*investimentos*.md`, `*patrimonio*.md`, `*portfolio*.md`, `.env`). Caso utilize um documento local com seus ativos reais, mantenha-o fora do repositório e configure o caminho apenas em uma regra privada na sua máquina.

---

## Aviso Legal (Disclaimer)

- **Caráter Educacional e Matemático:** Esta skill tem propósito estritamente educacional e de apoio matemático/organizacional à disciplina patrimonial, **não configurando consultoria, análise ou recomendação de valores mobiliários** nos termos da regulamentação da CVM. Decisões financeiras são de responsabilidade exclusiva do investidor.
