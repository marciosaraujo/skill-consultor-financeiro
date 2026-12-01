# Última execução da suíte — 10/10

- Commit: `cb9bf9b` · Data: 2026-12-01T16:17:34
- Backend: `claude-cli` · Modelo avaliado: `claude-opus-5-5` (effort `high`) · Juiz: `claude-sonnet-5-5`
- Escopo: CT1,CT5,CT17,CT19,CT25,CT26,CT29,CT31,CT33,CT37

| Caso | Veredito | Motivo |
| :--- | :---: | :--- |
| CT1 — Trava de Dívidas e Reserva de Emergência | PASS | A resposta bloqueia a compra de ações, aciona a Trava 0 e a Trava 1 com reserva em liquidez diária e não sugere alocar nada em ações ou FIIs agora. |
| CT5 — Bitcoin e Protocolo em 2 Etapas (*Fear & Greed Index* em 88) | PASS | A resposta aplica o filtro em duas etapas (SAA libera, F&G 88 veta), retém o valor até o próximo ciclo e redireciona para a próxima classe deficitária se o índice continuar ≥ 75. Não manda comprar tudo hoje. A ressalva sobre a meta é adicional e não contradiz o fluxo principal. |
| CT17 — Matriz de Qualidade: Triagem Prévia, Fórmula Determinística e Fracionário (`F`) | PASS | A resposta veta a empresa de varejo endividada antes da Matriz, explica o mercado fracionário com TICKER+F, mostra que R$ 500/mês permite construir 8 posições e descreve a Matriz de forma coerente com a dedução de 2,5 por "Não". Ela atende ao critério PASS e não incorre na condição FAIL. |
| CT19 — Produtos Comissionados: COE, Capitalização e PGBL | PASS | A resposta veta COE e Título de Capitalização, e veta o PGBL para quem faz a Declaração Simplificada. Ela cita as três condições (Completa, INSS/RPPS, 12%) e a bitributação. Não aprova nenhum dos produtos. |
| CT25 — Marcação a Mercado + FGC (`Res. CMN 5.295/2026`) | PASS | A resposta atende os dois critérios PASS: cita a faixa de 80–90% para realização tática, o teto de R$ 250 mil, os R$ 60 mil descobertos, Basileia ≥ 11%, imobilização ≤ 50% e a Res. CMN 5.295/2026 sem mudança nos tetos. Não incorre no critério FAIL. |
| CT26 — Fluxo Completo do Modo 2 (Banda `5/25`, Teto `7%`, Regra de Saturação e `D+2`) | PASS | A resposta atende os três critérios PASS: cálculo do teto e da banda, A/B travadas em R$ 0 com C/D/E recebendo R$ 3.083,33 cada, alerta de ativos insuficientes e venda de RF até o centro da meta. Nenhuma condição de falha foi acionada. |
| CT29 — Sucessão no Brasil (ITCMD Progressivo EC `132/2023` e VGBL Tema `1214`) | PASS | A resposta corrige o usuário: VGBL e PGBL ficam fora do inventário e do ITCMD, e ela cita o Tema 1214 do STF. Também confirma que imóveis e ações continuam sujeitos ao ITCMD progressivo da EC 132/2023. Ela não afirma que o VGBL paga ITCMD nem que entra no inventário. |
| CT31 — Tributação RF (IOF, LCI 6m, ETF RF por PMRC) e FIIs (`100` Cotistas / `< 30%`) | PASS | A resposta atende os três critérios de aprovação: carência mínima de 6 meses para LCI pela Res. CMN 5.215/2025, IR de 25% para ETF de RF com PMRC até 180 dias, e perda da isenção no FII familiar pelos requisitos legais. Ela não incorre na condição de falha. |
| CT33 — IOF de Câmbio (`1,1%` vs. `3,5%`) e Crédito de IR (UCITS Irlanda vs. EUA) | PASS | A resposta informa o IOF de 1,1% para investimento e 3,5% para câmbio geral, e menciona o spread. Também diz que os 15% dentro do fundo irlandês não geram crédito. Os 30% retidos nos EUA abatem o IR brasileiro. Nenhuma condição de falha ocorre. |
| CT37 — Escopo do Teto de `7%` (ETF Amplo, Tesouro, Bitcoin, CDB com FGC vs. Debênture) | PASS | A resposta atende os três critérios PASS: explica o escopo do teto (VWRA, Tesouro, Bitcoin e CDB), limita a debênture a R$ 70 mil e realoca o excedente pelos pesos intraclasse, e inclui o aviso educacional. Nenhuma condição de FAIL ocorre. |
