# Guia Tributário, Sucessório e de Proteção (Brasil & Exterior)

> **Normas fiscais e regulatórias verificadas em: `2026-12`.** Alíquotas e normas mudam com frequência; confirme sempre a legislação vigente antes de operações relevantes.

Referência complementar sob demanda para a skill `consultor-financeiro`.

---

## 1. Tributação de Renda Fixa, IOF e Operação de IR

### Tabela Regressiva de IR (CDB, RDB, LC, Tesouro Direto, Debêntures Comuns, Fundos Longos)
*O prazo é contado a partir da data de cada aplicação/compra:*
- **Até 180 dias:** `22,5%`
- **181 a 360 dias:** `20,0%`
- **361 a 720 dias:** `17,5%`
- **Acima de 720 dias:** `15,0%`

### IOF Regressivo (Primeiros 30 Dias)
- Incide apenas sobre o **rendimento** em resgates feitos antes de 30 dias corridos (`96%` no 1º dia até `0%` a partir do 30º dia). **ETFs de Renda Fixa e Ações em bolsa não sofrem IOF.**

### Títulos Isentos de IR para Pessoa Física e Carências Mínimas
- **Isentos de IR (rendimento):** LCI, LCA, CRI, CRA, Debêntures Incentivadas (`Lei 12.431/2011`) e LCD (Letra de Crédito do Desenvolvimento).
- **Carência/Vencimento Mínimo de LCI e LCA (`Res. CMN 5.215/2025`):**
  - **LCI e LCA sem índice de preços (CDI / Prefixado):** mínimo de **`6 meses`** (substituiu os prazos de 9/12 meses da `Res. CMN 5.118/2024`).
  - **LCA com índice de preços (IPCA):** mínimo de **`12 meses`**.
  - **LCI com atualização mensal por índice de preços:** mínimo de **`36 meses`**.

### ETFs de Renda Fixa (PMRC — `Lei 13.043/2014`)
- Não seguem o prazo do investidor, e sim o **Prazo Médio de Repactuação da Carteira (PMRC)** do fundo:
  - **PMRC `≤ 180` dias:** `25,0%` retidos na fonte.
  - **PMRC `181` a `720` dias:** `20,0%` retidos na fonte.
  - **PMRC `> 720` dias:** `15,0%` retidos na fonte.
- Sem *come-cotas* semestral e sem IOF.

### Operação Prática de IR na B3 e Renda Fixa
- **Apuração Mensal (B3):** Calcule o **Preço Médio ponderado** (somando corretagem/emolumentos ao custo). Compense prejuízos apenas dentro da mesma classe (ou entre operações comuns de ações/ETFs de ações, separando FIIs e *day trade*).
- **DARF Renda Variável B3:** Código **`6015`**, vencimento no **último dia útil do mês seguinte** ao da venda com lucro (se o valor devido for `< R$ 10,00`, acumule até atingir `≥ R$ 10,00`).
- **Declaração Anual (IRPF):** Informe posições em *Bens e Direitos* pelo **custo de aquisição** (nunca pela cotação de mercado).

---

## 2. Renda Variável, Dividendos (2026) e FIIs/Fiagros

- **Ações à Vista (`Lei 11.033/2004`, art. 3º, I):** Isenção de IR sobre o lucro somente se o **total alienado (vendido) no mês for `≤ R$ 20.000,00`**. Acima disso, paga `15%` sobre todo o lucro apurado no mês.
- **JCP (`LC 224/2025`):** Retenção definitiva na fonte de **`17,5%`** desde `01/01/2026`.
- **Dividendos (`Lei 15.270/2025`, vigente em 2026):**
  - Pagamentos/distribuições por uma **mesma empresa** à mesma PF residente acima de **`R$ 50.000,00/mês`** sofrem retenção na fonte de **`10%`** sobre o total pago no mês.
  - **Não Residentes (Exterior):** Pagamentos ou remessas de dividendos a **residentes no exterior** sofrem **IRRF de `10%`**, observadas as exceções ou os limites previstos no Acordo para Evitar Dupla Tributação aplicável. A transição abrange resultados apurados até 2025 com distribuição aprovada até `31/12/2025`, exigíveis conforme a legislação civil ou empresarial, desde que o pagamento siga o ato original de aprovação e ocorra até 2028.
  - **IRPF Mínimo (IRPFM):** Para quem possui renda global anual acima de **`R$ 600.000,00/ano`**, dividendos entram na base de verificação da alíquota efetiva mínima anual.
- **FIIs e Fiagros — Isenção de Rendimentos para PF (`Lei 11.033/2004`, art. 3º, III, com redação da `Lei 14.754/2023`, que elevou o mínimo de 50 para 100 cotistas e criou o limite de pessoas ligadas):**
  - Só há isenção de IR nos rendimentos mensais se cumulativamente: **(1)** fundo com **`≥ 100` cotistas**; **(2)** cotas negociadas exclusivamente em bolsa ou balcão organizado; **(3)** cotista PF detiver **`< 10%`** das cotas/rendimentos; e **(4)** grupo de **pessoas físicas ligadas** (cônjuge/parentes até 2º grau) detiver **`< 30%`** das cotas/rendimentos. Na venda de cotas com lucro, alíquota de **`20%`** (sem isenção mensal).

---

## 3. Câmbio, Exterior e Criptoativos (2026)

- **IOF no Câmbio (`Decreto 12.499/2025`, mantido pelo STF):** **`1,1%`** para remessas com finalidade de investimento no exterior; **`3,5%`** para câmbio geral, espécie e cartões internacionais.
- **Crédito de IR no Exterior (`Lei 14.754/2023`):** Apuração anual de **`15%`** no IRPF com compensação de lucros e prejuízos no exterior no mesmo ano-calendário. O imposto retido **diretamente na fonte nos EUA (`30%`)** sobre dividendos de ações e ETFs americanos **credita/abate** os `15%` devidos no Brasil, evitando bitributação (sem restituição da diferença). Já os **`15%` retidos internamente dentro de ETFs Irlandeses (UCITS)** ocorrem no nível do fundo e **NÃO geram crédito fiscal no Brasil** (a Irlanda não retém IR na distribuição a não-residentes, e ETFs de acumulação não pagam dividendo tributável aqui — tributa-se apenas o ganho de capital na venda).
- **Criptoativos (Nacional vs. Exterior + `DeCripto`):**
  - **Exchanges Domiciliadas no Brasil:** Isenção de IR sobre lucro pacífica quando o **total vendido ou permutado (inclusive troca cripto-por-cripto, somando todos os criptoativos) no mês for `≤ R$ 35.000,00`** (`Lei 9.250/1995`, art. 22, com limite da `Lei 11.196/2005`, art. 38). Acima disso, tributação progressiva (`15%` até `R$ 5M` de ganho, `17,5%` até `R$ 10M`, `20%` até `R$ 30M`, `22,5%` acima) paga via **DARF código `4600`** até o último dia útil do mês seguinte.
  - **Exchanges no Exterior:** **Sem isenção de `R$ 35 mil`** (e suas vendas **não entram** na soma mensal de `R$ 35 mil` das alienações no Brasil) — alíquota única de **`15%` anual** no IRPF (`Lei 14.754/2023`), com compensação de perdas no exterior.
  - **Autocustódia (*Cold/Hot Wallets*):** Para residente fiscal no Brasil, a Receita Federal considera que o criptoativo em autocustódia sem intermediário não está localizado no exterior. Na venda direta sem instituição estrangeira, apure o ganho de capital pelo regime brasileiro e some as alienações relevantes para o limite mensal de `R$ 35 mil`. Se o criptoativo for custodiado ou negociado por instituição no exterior, verifique o regime anual de aplicações no exterior conforme o art. 9º, § 2º, da `IN RFB 2.180/2024`. [Perguntas e Respostas da Receita Federal, questão 19](https://www.gov.br/fazenda/pt-br/acesso-a-informacao/perguntas-frequentes/tributacao-offshore/perguntas-e-respostas-offshores-in-rfb-2-180-22-05-24.pdf#page=14).
  - **Obrigação Acessória (`DeCripto` — `IN RFB 2.291/2025`, que substituiu a `IN RFB 1.888/2019` a partir de `07/2026`):** Prestação de informações de operações com ativos digitais à Receita Federal (atenção redobrada em P2P, autocustódia e plataformas estrangeiras). Em *Bens e Direitos*, declarar cada criptoativo com custo de aquisição `≥ R$ 5.000,00`.
  - **Altcoins:** Evitar especulação em tokens sem histórico/liquidez; restringir exposição cripto a Bitcoin (ou alocação residual consciente).

---

## 4. Seguros, Proteção Familiar e Sucessão no Brasil

- **Tripé de Proteção:**
  1. **Seguro de Vida:** Indispensável enquanto houver dependentes financeiros e patrimônio ainda não autossuficiente.
  2. **Seguro de Invalidez / DIT (Diária de Incapacidade Temporária):** Crítico para autônomos e profissionais liberais cuja renda depende diretamente do trabalho ativo.
  3. **Plano de Saúde:** Protege o patrimônio contra choques médicos catastróficos.
- **Reserva de Emergência por Estabilidade:** `6` meses de custo fixo (servidor público estável), `6` a `9` meses (CLT), `12` meses (autônomo/empresário).
- **Sucessão no Brasil:**
  - **ITCMD Progressivo (`EC 132/2023`):** Obrigatório em todos os estados conforme o valor do quinhão/doação (teto de `8%`), com incidência no domicílio do falecido para bens móveis/investimentos.
  - **VGBL e PGBL (`STF Tema 1214` / `LC 227/2026`, art. 150, III):** Não integram a herança, **não passam por inventário** e **não sofrem incidência de ITCMD**, no repasse por morte do titular aos beneficiários. O pagamento pode dar liquidez para custear o inventário sem esperar seu encerramento. Os imóveis e as ações que integram a herança continuam sujeitos às regras do ITCMD, inclusive às isenções aplicáveis. Informe que há prazos e documentação conforme o plano.
  - **Testamento e Holding Familiar:** Úteis para organizar partilha dentro da parte disponível (`50%`) ou estruturar patrimônios imobiliários/empresariais relevantes (avaliando sempre custo de manutenção vs. economia tributária).

---

## 5. Imóveis e Prevenção a Fraudes

- **Comprar vs. Alugar:** Compare o custo do aluguel anual frente ao custo de oportunidade do capital imobilizado (ou juros do financiamento) + custos de transação (`ITBI`, cartório, manutenção). **Método:** compare o custo anual de comprar (juros do financiamento + custos + rendimento perdido da entrada, contado **uma única vez**) com o aluguel anual; nunca abata o mesmo rendimento nos dois lados, para não contar o custo de oportunidade em dobro. Só compre financiado se couber com folga nos `30%` de custos fixos/metas e com entrada robusta.
- **SAC vs. Price:** Compare o mesmo valor financiado, taxa e prazo, sem correção monetária. No **SAC**, a amortização é constante, as prestações caem ao longo do tempo e o total de juros é menor. Na **Price**, a prestação inicial é menor e a soma de amortização e juros permanece constante, com mais juros no total. Indexadores, seguros e outros encargos podem alterar a prestação efetiva. Em ambos os sistemas, **amortizações extraordinárias devem reduzir sempre o prazo**.
- **Prevenção a Golpes e Fraudes:** Vete e alerte imediatamente contra pirâmides financeiras, esquemas de marketing multinível financeiro, "robôs" de operação automática com rentabilidade fixa e qualquer promessa de **retorno garantido acima do mercado** em renda variável ou cripto.
