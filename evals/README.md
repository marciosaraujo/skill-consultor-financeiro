# Histórico de avaliações

O histórico reúne as cinco execuções completas mais recentes da suíte de 40 casos, da mais recente à mais antiga. A versão e o commit identificam a skill avaliada.

**Codex (GPT)** passou de **37/40 na v2.4.16** para **39/40 na v2.4.17**, com GPT‑6.2 Sol em esforço médio e GPT‑6.3 Astra como juiz.

| Versão | Commit | Backend | Modelo avaliado | Juiz | Placar | Relatórios |
| --- | --- | --- | --- | --- | ---: | --- |
| 2.4.17 | `0e309a2` | `agy` | `gemini-helium-medium` | `gemini-4-carbon-medium` | 40/40 | [MD](./run-v2.4.17-gemini-helium-carbon.md) · [JSON](./run-v2.4.17-gemini-helium-carbon.json) |
| 2.4.17 | `8ce3001` | `codex-cli` | `gpt-6.2-sol` | `gpt-6.3-astra` | 39/40 | [MD](./run-v2.4.17-sol-6-2-astra-6-3.md) · [JSON](./run-v2.4.17-sol-6-2-astra-6-3.json) |
| 2.4.17 | `6110a6a` | `deepseek-api` | `deepseek-flash` | `deepseek-v4-pro` | 38/40 | [MD](./baseline-deepseek-flash-v4-pro.md) · [JSON](./baseline-deepseek-flash-v4-pro.json) |
| 2.4.16 | `d662d7c` | `codex-cli` | `gpt-6.2-sol` | `gpt-6.3-astra` | 37/40 | [MD](./baseline-sol-6-2-astra-6-3.md) · [JSON](./baseline-sol-6-2-astra-6-3.json) |
| 2.4.13 | `ff9d75a` | `agy` | `gemini-helium-medium` | `gemini-4-carbon-high` | 40/40 | [MD](./baseline-gemini-helium-carbon.md) · [JSON](./baseline-gemini-helium-carbon.json) |

O executor gera `last-run.*` para rodadas completas e `last-partial.*` para retestes ou execuções incompletas. Esses nomes são reservados para saídas locais. Ao registrar uma rodada completa, dê um nome distinto ao par Markdown/JSON, atualize a tabela e remova os relatórios que ficarem fora das cinco execuções mais recentes.
