# Referências de avaliação

Cada linha registra uma execução completa da suíte com 40 casos para uma dupla de modelos.
A versão e o commit identificam a skill avaliada. Os placares servem de referência para rodadas com a mesma configuração.

**Codex (GPT)** registrou **37/40** na v2.4.16 (`d662d7c`), com GPT‑6.2 Sol respondendo e GPT‑6.3 Astra julgando. [Relatório Markdown](./baseline-sol-6-2-astra-6-3.md) · [JSON](./baseline-sol-6-2-astra-6-3.json)

| Versão | Commit | Backend | Modelo avaliado | Juiz | Placar | Relatórios |
| --- | --- | --- | --- | --- | ---: | --- |
| 2.4.17 | `6110a6a` | `deepseek-api` | `deepseek-flash` | `deepseek-v4-pro` | 38/40 | [MD](./baseline-deepseek-flash-v4-pro.md) · [JSON](./baseline-deepseek-flash-v4-pro.json) |
| 2.4.16 | `d662d7c` | `codex-cli` | `gpt-6.2-sol` | `gpt-6.3-astra` | 37/40 | [MD](./baseline-sol-6-2-astra-6-3.md) · [JSON](./baseline-sol-6-2-astra-6-3.json) |
| 2.4.13 | `ff9d75a` | `agy` | `gemini-helium-medium` | `gemini-4-carbon-high` | 40/40 | [MD](./baseline-gemini-helium-carbon.md) · [JSON](./baseline-gemini-helium-carbon.json) |
| 2.4.10 | `b5fca17` | `claude-cli` | `claude-sonnet-5-5` | `claude-opus-5-5` | 40/40 | [MD](./baseline-sonnet-5-5-opus-5-5.md) · [JSON](./baseline-sonnet-5-5-opus-5-5.json) |
| 2.4.9 | `567063d` | `claude-cli` | `claude-haiku-5-5` | `claude-opus-5-5` | 39/40 | [MD](./baseline-haiku-5-5-opus-5-5.md) · [JSON](./baseline-haiku-5-5-opus-5-5.json) |
| 2.4.3 | `f5295b5` | `agy` | `gemini-4-hydrogen-medium` | `gemini-4-neon-high` | 40/40 | [MD](./baseline-gemini-hydrogen-neon.md) · [JSON](./baseline-gemini-hydrogen-neon.json) |
| 2.4.2 | `879a8f3` | `claude-cli` | `claude-haiku-5-5` | `claude-sonnet-5-5` | 34/40 | [MD](./baseline-haiku-5-5-sonnet-5-5.md) · [JSON](./baseline-haiku-5-5-sonnet-5-5.json) |

O executor gera `last-run.*` para rodadas completas e `last-partial.*` para retestes ou execuções incompletas. Esses nomes são reservados para saídas locais. Para atualizar uma referência, copie os dois relatórios completos para o par de arquivos da dupla e atualize este índice.

[Auditoria da v2.4.12](../docs/auditoria-v2.4.12.md)
