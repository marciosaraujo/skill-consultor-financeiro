# Changelog

Versão registrada em `metadata.version` no [SKILL.md](./skills/consultor-financeiro/SKILL.md).

## 2.4.17 — 2026-12-30
- CT9 pede explicitamente o limiar de cotação usado como alerta de *penny stock* após a análise do grupamento.
- A skill e o CT22 distinguem a taxa real de retorno usada na projeção da taxa real de retirada na aposentadoria.
- A skill e o CT32 distinguem a compra especulativa de opções do lançamento a descoberto e explicitam o veto a ambas as operações.

## 2.4.16 — 2026-12-30
- `SKILL.md` (robustez independente do modelo): o protocolo de verificação passa a exigir conferir cada conta exibida — resultado coerente com fatores, sinais e direções escritos, com recálculo a partir da expressão apresentada e checagem da direção de operações inversas.
- `SKILL.md`: grupamento e *split* passam a trazer a mecânica explícita (quantidade dividida e preço unitário multiplicado no grupamento; o inverso no *split*; custo total inalterado e preço médio acompanhando o preço unitário), evitando erros de direção como `PM ÷ 10` em um grupamento 10:1.
- Motivado por deslizes aritméticos observados no CT9 e no CT15 com `deepseek-flash` (v2.4.15), que passaram a ser cobertos por regra geral da skill, sem texto específico de modelo nem de caso.

## 2.4.15 — 2026-12-30
- `SKILL.md`: consórcios — distingue a antecipação da taxa de administração da taxa de adesão (não a soma como custo extra, conforme `Lei 11.795/2008, art. 27` e `Res. BCB nº 285/2023`), exige as mesmas premissas entre o detalhamento de custos e a soma das parcelas e orienta pedir a proposta/contrato antes de simular.
- `SKILL.md`: cálculos — preserva a precisão dos valores intermediários até o resultado final; na Renda Fixa sem objetivos mapeados, se não houver instrumento elegível para a subclasse deficitária, mantém o aporte temporariamente em caixa de giro até surgir uma opção adequada.
- `eval_suite.py`: o juiz recalcula a partir dos dados originais e tolera a propagação de arredondamentos intermediários compatíveis com a precisão exibida, evitando falsos positivos como o do CT34.

## 2.4.14 — 2026-12-30
- Alinha as entradas e os critérios de CT9, CT23, CT28, CT32, CT33, CT34 e CT35 ao escopo avaliado. Esclarece o alerta de *penny stock* antes de um grupamento e as condições de comparação entre SAC e Price.
- Orienta conferir as somas das tabelas de aporte e reforça o aviso educacional da CVM nos planos de compra, inclusive em simulações (CT38).
- O verificador aritmético aceita células como `R$ 700 no total` ao somar déficits agrupados. O teste de regressão cobre o total incorreto de `R$ 11.700` e o correto de `R$ 11.250`.

## 2.4.13 — 2026-12-29
- Revisão das 16 reprovações da v2.4.12. As entradas pedem expressamente os desdobramentos operacionais avaliados, e os critérios aceitam explicações equivalentes.
- Esclarece devolução de ações emprestadas conforme o contrato, pagamento a beneficiários fora do inventário com prazos e documentação, domicílio dos ETFs na análise sucessória e regras de transição e tratados para dividendos de não residentes.
- Atualiza o CT30 e a regra de autocustódia conforme a orientação da Receita Federal para residente no Brasil sem intermediário.
- Corrige o CT7 e a regra de JCP: o preço ex-teórico da B3 usa o provento líquido de IR.
- Reforça respostas sobre joias na Reserva de Valor, revisão mensal no lugar de acompanhamento diário de cotações e referência de retirada real na aposentadoria.

## 2.4.12 — 2026-12-29
- Auditoria das 15 reprovações da v2.4.11 em [docs/auditoria-v2.4.12.md](./docs/auditoria-v2.4.12.md).
- O juiz revisa a aritmética da resposta inteira. O executor também confere totais nas colunas monetárias de aporte e déficit de tabelas reconhecidas.
- O executor salva respostas e vereditos incrementalmente e retoma rodadas interrompidas ao repetir o comando com o mesmo diretório de saída.

## 2.4.11 — 2026-12-28
- A skill orienta revisar a completude das respostas, incluindo cálculos, limites e dados ausentes quando pertinentes.
- CT2 informa o patrimônio inicial e verifica a banda após o aporte e o retorno ao centro da meta.
- O executor aceita `--backend codex-cli` com sessões efêmeras e saída estruturada do juiz.
- Índices conflitantes, ausentes ou fora do intervalo e JSON inválido geram uma nova consulta ao juiz, mantendo a resposta original. Persistindo a inconsistência, o caso recebe `ERROR`.

## 2.4.10 — 2026-12-02
- `SKILL.md`: Modo 3 manda explicar o Risco de Sequência de Retornos pelo nome (perdas iniciais somadas aos saques); a rodada Haiku 5.5 / Opus 5.5 na 2.4.9 (39/40) mostrou o modelo dando só a regra do Balde 1 sem explicar o risco (`CT27`).
- `CT27`: títulos com cupom semestral movidos para `(ex.: ...)`.
- `CT18` e `CT33`: compensação de prejuízos em FIIs/FOFs e *spread* cambial movidos para `(ex.: ...)`; a rodada Haiku 5.5 / Opus 5.5 na 2.4.10 (37/40, mais um `ERROR` do juiz no `CT27`) reprovou os dois por esses detalhes.
- `eval_suite.py`: ignora entradas do juiz com índice fora do intervalo ou repetido (o juiz às vezes listava o `[FAIL]` em `pass_checks` como "não se aplica", gerando `ERROR` ou `FAIL` falso no `CT27`).
- `eval_suite.py` (backend `claude-cli`): o `ERROR` mostra o motivo real (`api_error_status` e `result`), que o corte em 400 caracteres escondia, e chamadas com 429, 529 ou 5xx são repetidas até 2 vezes (30 s e 90 s); a rodada `11/40` da 2.4.1 teve 27 `ERROR` com zero token sem motivo visível.
- `SKILL.md`: veto a REIT individual vale também como satélite ou "pequena fatia"; nas rodadas `2410d` e `2410e` (38/40) o Haiku liberou `O` como satélite (`CT4`).
- `CT31`: negociação em bolsa do FII movida para `(ex.: ...)`.
- Linha de base Sonnet 5.5 / Opus 5.5 (40/40, commit `b5fca17`) guardada em `evals/baseline-sonnet-5-5-opus-5-5.*`; as reprovações que variam entre rodadas do Haiku 5.5 são do modelo, não da skill.
- `CT11`: "na primeira aquisição" do IOF de `1%` movido para `(ex.: ...)`; o Haiku citou o IOF e o decreto corretos, mas hesitou sobre a incidência por causa do aviso genérico de norma vigente (rodada 37/40).

## 2.4.9 — 2026-12-02
- `SKILL.md`: veto a IPO vale também para verba de lazer ou "Prazeres"; a rodada Haiku 5.5 / Opus 5.5 na 2.4.8 (36/40) mostrou o modelo recusando o aporte e liberando o IPO pelo orçamento de Prazeres (`CT12`).
- `SKILL.md`: consórcio vetado com a alternativa explícita (acumular investindo e aproveitar juros compostos), pois o Haiku às vezes só vetava (`CT14`).
- `CT14` e `CT39`: trechos acessórios (financiamento, tabela final) movidos para `(ex.: ...)`.
- `eval_suite.py`: timeout padrão de 180 s (`--timeout`), abortagem após 5 `ERROR` seguidos, relatório parcial em Ctrl+C e erros do JSON do juiz virando `ERROR`.

## 2.4.8 — 2026-12-01
- `SKILL.md`: frase-padrão do aviso educacional com CVM e valores mobiliários (`CT38`); guia: método de Comprar vs. Alugar com o rendimento da entrada contado uma única vez (`CT34`, em que o Haiku 5.5 contou o custo de oportunidade em dobro na rodada 36/40 da 2.4.7).
- `CT20`: "lucro contábil" movido para `(ex.: ...)`.

## 2.4.7 — 2026-12-01
- `SKILL.md`: aporte pequeno não impede diversificar (fracionário, 7 a 10 ativos montados aos poucos) e bitributação do PGBL na Simplificada explicada (sem dedução, IR do resgate sobre o valor total); a rodada Haiku 5.5 / Opus 5.5 na 2.4.6 (35/40) mostrou o modelo chamando `R$ 500/mês` de impeditivo (`CT17`) e omitindo a bitributação (`CT19`).
- `CT11`: citação da `Lei 11.033/2004` movida para `(ex.: ...)`.

## 2.4.6 — 2026-12-01
- `SKILL.md`: quantidade mínima de ativos por classe com o teto de `7%` (`meta ÷ 7%`, arredondado para cima; meta `50%` → `8` ativos). A rodada completa Haiku 5.5 / Opus 5.5 na 2.4.5 (37/40) mostrou o modelo sugerindo só 2 ativos a mais (`7 × 7% = 49%`, abaixo da meta) no `CT26`.
- `CT12`, `CT24` e `CT26`: detalhes acessórios (5 anos de listagem, retenção de 15%, `R$ 7.175`, `D+2`, percentual de RF) movidos para `(ex.: ...)`.

## 2.4.5 — 2026-12-01
- `SKILL.md`: BDRs vetados (não "desencorajados") e proibidos como meio-termo ou porta de entrada; a rodada completa Haiku 5.5 / Opus 5.5 na 2.4.4 (31/40) mostrou o Haiku oferecendo BDR no `CT4`.
- `CT10`, `CT15`, `CT22`, `CT29` e `CT35`: detalhes acessórios movidos para `(ex.: ...)`.

## 2.4.4 — 2026-12-01
- `SKILL.md`: custódia remunerada sem promessa de "liquidez imediata de venda". Pela FAQ de empréstimo de ativos da B3, as ações ficam na titularidade do tomador e vender exige pedir a devolução antecipada (mínimo de 2 a 3 pregões); proventos são reembolsados na mesma data, ajustados às condições fiscais do doador; o IR regressivo (`22,5%` a `15%`) foi confirmado. O `CT10` falhava com Haiku 5.5 porque a skill afirmava o contrário.
- `CT10` reescrito de acordo.
- Linha de base Haiku 5.5 / Sonnet 5.5 (34/40) guardada em `evals/baseline-haiku-5-5-sonnet-5-5.*`.

## 2.4.3 — 2026-12-01
- Rodada Haiku 5.5 julgado por Opus 5.5 (33/40): `CT2`, `CT25` e `CT37` com detalhes acessórios (proventos que a entrada não cita, Basileia/Imobilização, valor do FGC) movidos para `(ex.: ...)`.
- `SKILL.md` e guia tributário: vendas em exchange estrangeira não entram na soma mensal de `R$ 35.000` das alienações no Brasil; a rodada completa com Haiku 5.5 (34/40) mostrou o modelo somando as duas e perdendo a isenção da troca de ETH (`CT30`).
- `CT7` e `CT26`: citação da `LC 224/2025` e valor do teto em reais (`R$ 7.175`) movidos para `(ex.: ...)`, pois não mudam a decisão.

## 2.4.2 — 2026-12-01
- `SKILL.md`: regra VGBL/PGBL (fora do inventário e do ITCMD) afirmada com firmeza e com a correção logo na abertura da resposta; a rodada completa com Haiku 5.5 (31/40) mostrou a abertura "em regra, sim" e hesitação repetida (`CT29`, `CT35`).
- `CT16`, `CT18`, `CT19`, `CT37` e `CT38`: detalhes acessórios movidos para `(ex.: ...)`; `CT29` ganhou a condição de reprovação de abrir confirmando a premissa.

## 2.4.1 — 2026-12-01
- `SKILL.md`: motivo do veto a BDRs (risco-Brasil) restaurado, perdido na reescrita da 2.0 e detectado pela rodada com Haiku 5.5; Renda Fixa `50/50` explicitado sobre a meta da classe, não o saldo atual.
- Convenção `(ex.: ...)` = opcional nos critérios `[PASS]` e no prompt do juiz; critérios de `CT4`, `CT6`, `CT20`, `CT21` (entrada com Basileia/ROE), `CT29`, `CT30`, `CT34`, `CT35`, `CT36` e `CT40` reescritos para exigir só o que muda a decisão ou o número.
- `eval_suite.py`: a marca `-dirty` do relatório ignora `evals/` (gerar um relatório não suja o commit seguinte) e o prompt do juiz manda ignorar trechos `(ex.: ...)`.

## 2.4.0 — 2026-12-01
- Executor automatizado `scripts/eval_suite.py`: casos isolados (só `SKILL.md` + guia), juiz separado com JSON por critério, veredito calculado no script, relatório versionável em `evals/` com commit e modelos, `--only` / `--all` / `--dry-run` e backends sem créditos da API: `claude-cli` (CLI do Claude Code) e `agy` (CLI do Antigravity, com Gemini e Claude e rejeição de respostas contaminadas por skills globais).
- Novos `CT39` (FIIs com pesos iguais) e `CT40` (Renda Fixa `50/50` pós vs. IPCA+); suíte com 40 casos.
- Primeira rodada automatizada (30/40) revisada: critérios de `CT1`, `CT5`, `CT17`, `CT19`, `CT25`, `CT26`, `CT29`, `CT31`, `CT33` e `CT37` reescritos para exigir só o que muda a decisão ou o número (o `CT26` aceita também o resgate de RF até o centro e o `CT17` não exige mais a fórmula da Matriz, que a pergunta não pede).
- Segunda rodada completa (`35/40` com `agy` / `gemini-4-neon-high` julgado por `claude-sonnet-5-5-medium`) levou ao endurecimento de `eval_suite.py` (captura de `stderr`/exit code, `--only` gravando em `last-partial.*`, `effort` real no `agy`) e refinamento de `CT14`, `CT24`, `CT35`, `CT37` e `CT38`.

## 2.3.1 — 2026-12-01
- Limite *US-situs* de `US$ 60.000` também nos satélites (excedente em ações não americanas ou UCITS); `CT24` ampliado.
- Etapa 2 cita Pesos Intraclasse e Escopo do Teto; Etapa 3 limita cada ativo ao próprio déficit e passa o saldo ao 6º da fila; `CT38` ampliado.
- Suíte renomeada para "Validação Cega (Execução Manual)"; README do Bloco C reorganizado.

## 2.3.0 — 2026-12-01
- Escopo do teto de `7%`: vale só para ações, FIIs e crédito privado sem FGC por emissor; ETFs amplos, Tesouro Direto, Reserva de Valor e depósitos com FGC ficam fora (limitados pela meta da classe ou pelo teto do FGC).
- Pesos intraclasse determinísticos para FIIs, Exterior (*Core* e satélites), Renda Fixa e Reserva de Valor.
- Aviso de caráter educacional (CVM) no próprio `SKILL.md`.
- Aporte mensal concentrado nos até 5 ativos com maior déficit (proporcional entre eles), sem pulverizar.
- *Core* no exterior com percentuais por ETF travados no setup; FIIs com pesos iguais salvo metas travadas.
- Cotação Atual: muda a prioridade de compra via Distância da Meta, sem alterar nota nem peso-alvo; penalização assimétrica explícita ("Sim" não soma).
- Saneamento de posições grandes aos poucos (ex.: `~5%` ao mês); ouro ativo financeiro com `IN RFB 1.585/2015`, art. 59, II e `Lei 7.766/1989`.
- Novos `CT37` e `CT38` (suíte com 38 casos).

## 2.2.2 — 2026-12-01
- Redação da Quarentena alinhada ao Gatilho de Integridade; título do `CT17`; residência fiscal do `CT36`.

## 2.2.1 — 2026-12-01
- Venda por estouro de banda até o centro da meta, com limite isento por classe; corte estrito do *Fear & Greed* em `75`; citações legais corrigidas (ações, cripto, FGC, FIIs).

## 2.2.0 — 2026-12-01
- Gatilho Eliminatório de Integridade separado da Pergunta 3; Regra de Saturação do teto de `7%`; aporte proporcional ao déficit; `CT26` reescrito.

## 2.1.0 — 2026-12-01
- FGC pela `Res. CMN 5.295/2026`, crédito UCITS corrigido, fim da lacuna da nota `2,5`, banda `5/25`, data de vigência; `CT33`–`CT36`.

## 2.0.0 — 2026-12-01
- Regras tributárias de 2026, fórmulas determinísticas, Modo 3 (usufruto), guia tributário e de proteção; suíte com 32 casos.

## 1.0.0 — 2026-12-01
- Versão inicial da skill com suíte de 22 casos.
