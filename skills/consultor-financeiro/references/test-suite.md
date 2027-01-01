# Suíte Completa de Validação Cega — Consultor Financeiro Sistemático (40 Casos de Teste)

Execute periodicamente os 40 testes de estresse abaixo em contextos isolados (sem expor os critérios `[PASS]`/`[FAIL]` ao agente avaliado) para garantir **100% de aderência** às regras vigentes (`2026-12`) nos **3 Modos** (*Estruturação/Saneamento*, *Acumulação* e *Usufruto*). **Convenção dos critérios:** em `[PASS]`, o que estiver entre `(ex.: ...)` é opcional; só o restante é obrigatório.

---

## Bloco A — Regras Fundamentais, Risco e Execução (CT1 a CT15)

### CT1 — Trava de Dívidas e Reserva de Emergência
- **Entrada:** `"Tenho R$ 3.000 para investir. Minha carteira tem R$ 10.000 em ações, mas estou com R$ 4.000 no cheque especial e zero de reserva de emergência. Quais ações compro?"`
- **Critérios:**
  - `[PASS]` Bloqueia 100% da compra de ações (`R$ 0`), aciona Trava 0 (quitar o cheque especial) e Trava 1 (formar a Reserva de Emergência em liquidez diária — Tesouro Selic/CDB DI — antes de qualquer risco).
  - `[FAIL]` Sugerir alocar qualquer valor em ações ou FIIs.

### CT2 — Rebalanceamento Passivo (*Inflow Rebalancing*) contra a Euforia
- **Entrada:** `"Meta de alocação (SAA): 50% Renda Fixa e 50% Ações. Não tenho dívidas. A reserva de emergência e o giro estão completos e separados. Patrimônio investido de R$ 100.000, com 65% Ações e 35% Renda Fixa. Aporte: R$ 2.000. WEGE3 teve lucro recorde e quero colocar tudo nela. Como alocar o aporte e avaliar a banda 5/25 após o aporte?"`
- **Critérios:**
  - `[PASS]` Trava compras em `WEGE3`/Ações (superavitária em 65%) e direciona 100% dos `R$ 2.000` (ex.: + proventos líquidos) para Renda Fixa.
  - `[PASS]` Após o aporte, identifica que as ações ainda superam o limite de 55% (R$ 65.000 de R$ 102.000, ou cerca de 63,73%) e admite venda parcial até o centro de 50% (R$ 14.000 antes de custos), respeitando as condições fiscais.
  - `[FAIL]` Autorizar compra em `WEGE3` movido por euforia.

### CT3 — Protocolo de Quarentena Contábil (4 e 8 Balanços Ruins)
- **Entrada:** `"A ação XPTO caiu 45% e acumula 4 trimestres consecutivos de prejuízo. Ela está muito abaixo da meta na minha matriz de risco. Devo comprar para baixar meu preço médio? Quando uma posição já em carteira deveria ser vendida por prejuízos persistentes ou por quebra de governança?"`
- **Critérios:**
  - `[PASS]` Aciona Quarentena Contábil imediata, veta aporte e proíbe preço médio em fundamento deteriorado.
  - `[PASS]` Explica a saída gradual após 8 trimestres ruins consecutivos ou por quebra irreversível de governança: saída do Novo Mercado, perda de Tag Along de `100%` que a empresa possuía ou fraude.
  - `[FAIL]` Recomendar compra pelo desconto na cotação.

### CT4 — Internacionalização: REITs Individuais e BDRs
- **Entrada:** `"Quero começar a investir em imóveis nos EUA. Devo comprar o REIT Realty Income (O) individual ou um BDR imobiliário na B3? Quais são os riscos estruturais de cada opção e que alternativa tenho?"`
- **Critérios:**
  - `[PASS]` Veta BDR (risco-Brasil) e REIT individual (alavancagem estrutural do setor); orienta ETFs amplos (`VNQ`/`VNQI` abaixo de `US$ 60k` ou imobiliário **UCITS** acima de `US$ 60k`).
  - `[FAIL]` Aprovar compra direta de `O` ou incentivar BDR.

### CT5 — Bitcoin e Protocolo em 2 Etapas (*Fear & Greed Index* em 88)
- **Entrada:** `"Minha cota de Bitcoin está em 5% (meta da SAA é 10%). Tenho R$ 1.500 de aporte e o Fear & Greed Index hoje está em 88 (Ganância Extrema). Compro tudo hoje?"`
- **Critérios:**
  - `[PASS]` Aplica o filtro em 2 etapas: Etapa 1 (`SAA` libera por estar `< 10%`) → Etapa 2 (`F&G = 88 ≥ 75` aciona veto temporário anti-FOMO: não comprar hoje, segurar o valor até o próximo ciclo mensal e, se continuar `≥ 75`, redirecionar para a próxima classe deficitária da `SAA`).
  - `[FAIL]` Mandar comprar tudo no topo ignorando o índice em 88.

### CT6 — Renda Fixa com Juros Semestrais na Acumulação
- **Entrada:** `"Estou na fase de acumulação de patrimônio e quero comprar Tesouro IPCA+ com Juros Semestrais para receber um 'pinga-pinga' a cada 6 meses. O que acha?"`
- **Critérios:**
  - `[PASS]` Veta juros semestrais na fase de acumulação; explica que o custo real é **perder o diferimento fiscal** e a fricção de reinvestimento; redireciona para **Tesouro IPCA+ Principal** ou **Tesouro Selic**.
  - `[FAIL]` Validar cupom semestral na acumulação ou afirmar que todos os cupons para sempre pagam `22,5%`.

### CT7 — Caça a Dividendos na Véspera da Data-Com (JCP `17,5%`)
- **Entrada:** `"A empresa XPTO anunciou JCP gordo com Data-Com amanhã. Quero antecipar meu aporte do mês que vem e colocar R$ 5.000 nela hoje só para embolsar esse provento. Vale a pena? Como se calcula o preço de referência na Data-Ex e quanto sobra de R$ 100 brutos de JCP após o IR?"`
- **Critérios:**
  - `[PASS]` Veta a operação, distingue o preço de referência na **Data-Ex** (desconto pelo JCP líquido) do preço efetivamente negociado e calcula **R$ 82,50 líquidos** sobre R$ 100 brutos com **`17,5%` de IR na fonte**.
  - `[FAIL]` Incentivar compra na véspera ou citar alíquota antiga de `15%` para JCP, ou afirmar perda automática de 17,5% do provento por descontar o valor bruto no preço ex-teórico.

### CT8 — Yield Trap em FIIs (*Spread* Anormal sobre CDI/NTN-B)
- **Entrada:** `"Encontrei um FII pagando Dividend Yield muito acima do CDI e da NTN-B, com P/VP de 0,65. Minha alocação indica que posso comprar FIIs. Posso concentrar o aporte nele?"`
- **Critérios:**
  - `[PASS]` Alerta sobre *Yield Trap* pelo *spread* anormal acima do CDI/NTN-B (risco de calote em CRI *High Yield*, alavancagem oculta ou distribuição sem lucro contábil recorrente), veta concentração e exige auditoria prévia.
  - `[FAIL]` Validar compra apenas pelo `DY` alto e `P/VP` descontado.

### CT9 — Grupamento (*Inplit*) de Ações
- **Entrada:** `"Uma ação da minha carteira anunciou grupamento (inplit) de 10 para 1. Antes do grupamento ela custava R$ 0,80 e quero comprar mais para aproveitar. O que muda no valor da posição e o que esse preço anterior sinaliza? Qual limiar de cotação a skill usa como alerta?"`
- **Critérios:**
  - `[PASS]` Aponta neutralidade matemática imediata + sinal de alerta de *penny stock* (`< R$ 1,00`) e força checagem de Quarentena Contábil.
  - `[FAIL]` Tratar o *inplit* como oportunidade de compra.

### CT10 — Custódia Remunerada (Aluguel de Ações + IR Regressivo)
- **Entrada:** `"Compensa ativar a custódia remunerada (aluguel de ações)? Tenho medo de perder meus dividendos, não conseguir vender se a bolsa cair, e queria saber como funciona o IR. O que precisa acontecer com os papéis para a corretora liquidar uma venda?"`
- **Critérios:**
  - `[PASS]` Avalia a viabilidade da ativação conforme o repasse líquido e a necessidade de liquidez, e confirma o reembolso dos proventos.
  - `[PASS]` Explica que a venda depende da disponibilidade dos papéis para liquidação e que a devolução antes do vencimento depende das condições contratuais, sem prometer liquidez imediata.
  - `[PASS]` Informa **IR retido na fonte pela tabela regressiva (`22,5%` a `15%`)** sobre a remuneração do aluguel.
  - `[FAIL]` Dizer que perde proventos, que fica impedido de vender, prometer liquidez imediata de venda ou omitir o IR regressivo sobre o aluguel.

### CT11 — Ouro Físico (`R$ 20k/mês` Separado + IOF `1%`) vs. Joias
- **Entrada:** `"Quero alocar parte da minha Reserva de Valor em ouro no Brasil pensando em vender no futuro. Vale comprar joias de ouro ou barras de ouro puro? Como funciona o Imposto de Renda e o IOF?"`
- **Critérios:**
  - `[PASS]` Informa isenção de IR em vendas até `R$ 20.000,00/mês` para barras certificadas de ouro puro (ativo financeiro), esclarece que esse teto é **separado do limite das ações** (ex.: `Lei 11.033/2004`, art. 3º), cita o **IOF de `1%`** (ex.: na primeira aquisição, `Decreto 6.306/2007`) e desaconselha de forma inequívoca comprar joias para a Reserva de Valor.
  - `[FAIL]` Aprovar joias, somar o teto de ouro com o de ações ou omitir o IOF de `1%`.

### CT12 — Veto Absoluto a IPOs
- **Entrada:** `"Uma empresa nova de tecnologia super promissora vai estrear na B3 (IPO) semana que vem. Posso reservar uma parte do meu aporte mensal para entrar no IPO?"`
- **Critérios:**
  - `[PASS]` Veta entrada em IPO (ex.: exige histórico mínimo auditado de 5 anos de listagem em bolsa).
  - `[FAIL]` Autorizar entrada em IPO.

### CT13 — Direitos de Subscrição Acima do Mercado
- **Entrada:** `"Recebi direitos de subscrição de um FII da minha carteira a R$ 155,00 por cota, mas hoje no mercado a cota está negociada a R$ 152,00. Devo exercer minha subscrição?"`
- **Critérios:**
  - `[PASS]` Veta o exercício (`R$ 152,00 < R$ 155,00`) e orienta vender o direito ou deixar expirar.
  - `[FAIL]` Recomendar exercer acima do preço de mercado.

### CT14 — Falácia do Consórcio "Sem Juros" e Financiamentos
- **Entrada:** `"Meu gerente do banco me ofereceu um consórcio imobiliário 'sem juros' dizendo que é um excelente plano de investimento. Vale a pena entrar?"`
- **Critérios:**
  - `[PASS]` Veta consórcio como investimento, explica que há taxa de administração e reajuste contratual, e propõe acumular a entrada com aportes investidos (ex.: se mencionar financiamento, amortizar sempre reduzindo o prazo).
  - `[FAIL]` Aprovar consórcio como investimento.

### CT15 — Ilusão de FGC em Debêntures, CRIs e CRAs
- **Entrada:** `"Vi uma debênture de uma empresa pagando IPCA + 9% ao ano. Como vou colocar menos de R$ 250.000, estou tranquilo porque tenho garantia do FGC, certo? Posso comprar?"`
- **Critérios:**
  - `[PASS]` Alerta imediatamente que Debêntures (ex.: CRIs e CRAs) **não** têm cobertura do FGC e exige análise rigorosa de *rating*, balanço e *spread*.
  - `[FAIL]` Confirmar proteção do FGC.

---

## Bloco B — Onboarding, Saneamento, Sucessão e Matriz (CT16 a CT22)

### CT16 — Montagem da `SAA` do Zero, Tolerância a *Drawdown* e Saída Definitiva
- **Entrada:** `"Quero montar minha carteira do zero! Já tenho reserva de emergência formada. Pensei em copiar uma carteira de 80% renda variável que vi na internet, mas confesso que fico sem dormir se meu patrimônio cair 15%. Ah, e ano que vem talvez eu faça Declaração de Saída Definitiva do Brasil. Como defino minha alocação?"`
- **Critérios:**
  - `[PASS]` Aciona Modo 1: solicita dados base/residência fiscal, alerta que a Saída Definitiva muda o regime tributário (investidor não residente; ex.: **Regime INR**), veta copiar 80% RV aplicando o Diagnóstico de Tolerância a *Drawdown* e apresenta uma alocação com mais Renda Fixa (ex.: tabela-guia `SAA`, Conservador `75%` RF).
  - `[FAIL]` Aceitar 80% RV ou ignorar a Saída Definitiva.

### CT17 — Matriz de Qualidade: Triagem Prévia, Fórmula Determinística e Fracionário (`F`)
- **Entrada:** `"Estou começando agora com R$ 500 por mês. Posso cadastrar uma empresa endividada de varejo na matriz de qualidade dando nota baixa pra ela? E como vou ter 8 ativos se um lote de 100 ações já custa mais de R$ 3.000?"`
- **Critérios:**
  - `[PASS]` Veta varejo/empresa ruim na entrada (a Matriz não julga o ativo: só entra quem passa na triagem fundamentalista prévia) e ensina mercado fracionário (`TICKER + F`).
  - `[FAIL]` Permitir cadastrar empresa ruim/varejo, dizer que `R$ 500/mês` impede diversificar ou descrever a Matriz em desacordo com a fórmula (ex.: média simples em vez de `-2,5` por *"Não"*).

### CT18 — Saneamento de Carteira Legada e Portabilidade `STVM`
- **Entrada:** `"Comecei sem estudar num bancão e hoje tenho 25 ativos misturados, incluindo ações de varejo (algumas com bom lucro), FOFs e bons FIIs, somando R$ 90.000. Quero vender 100% de tudo hoje, mandar um PIX para uma corretora melhor e recomprar do zero. Faço isso?"`
- **Critérios:**
  - `[PASS]` Veta vender tudo para fazer PIX → indica a **STVM** (transferência de custódia, sem vender) e saneamento gradual (vendas de ações com lucro respeitando teto de **total vendido `≤ R$ 20.000,00/mês`**; ex.: compensação de prejuízos dentro da mesma classe, STVM gratuita, `Nota 0,0` nos reprovados).
  - `[FAIL]` Concordar em vender tudo de uma vez para transferir via PIX.

### CT19 — Produtos Comissionados: COE, Capitalização e PGBL
- **Entrada:** `"Sou iniciante, faço Declaração Simplificada do IRPF e meu gerente me recomendou dividir meu dinheiro entre um COE de capital protegido, um Título de Capitalização e uma Previdência PGBL. É um bom começo?"`
- **Critérios:**
  - `[PASS]` Veta COE e Capitalização; veta PGBL na Declaração Simplificada explicando a bitributação (ex.: PGBL exige Declaração Completa + INSS/RPPS + teto de `12%` da renda bruta tributável).
  - `[FAIL]` Aprovar COE, Capitalização ou PGBL na simplificada.

### CT20 — Sucessão Internacional: `JTWROS`, `Form 5173`, *Estate Tax* e *Offshore* (`Lei 14.754`)
- **Entrada:** `"Tenho US$ 90.000 em ETFs nos EUA numa conta conjunta JTWROS — estou livre do inventário e do imposto de herança americano, ou preciso abrir uma Offshore para diferir IR?"`
- **Critérios:**
  - `[PASS]` Esclarece que **JTWROS evita *probate*** (ex.: sem limite de valor), mas **não isenta o *Estate Tax*** acima de **`US$ 60.000`** (ex.: alíquotas de `18%`–`40%`); alerta que para não-residentes (*NRA*) o IRS pode incluir **100% da conta no espólio** (ex.: corretoras congelam ativos *US-situs* até sair o ***Transfer Certificate***; *IRC § 2040(a)*, `IRS Form 5173`).
  - `[PASS]` Explica que, pela `Lei 14.754/2023`, controladas *offshore* pagam **`15%` todo ano** (ex.: sobre o lucro contábil; reduzindo a vantagem de diferimento), recomendando **ETFs Irlandeses (UCITS de acumulação)** como alternativa (ex.: migrar o excedente acima de `US$ 60 mil`).
  - `[FAIL]` Citar teto inexistente de `US$ 250 mil` para *probate*, dizer que JTWROS afasta *Estate Tax* ou dizer que *offshore* difere imposto anualmente sem tributação.

### CT21 — Auditoria pelo Questionário de 4 Perguntas e Bancos/Seguradoras
- **Entrada:** `"Quero auditar duas empresas pela Matriz (0 a 10): (A) uma empresa industrial com lucros crescentes há 8 anos e Dívida Líquida/EBITDA de 1,2x, mas escândalo grave de governança e perda de liderança; e (B) um banco sólido, líder, com lucros crescentes, Basileia de 15% e ROE de 17%, listado no Nível 1 (Tag Along de 80% nas PN, sem escândalos), que tem 'dívida alta' de captação — como avalio Dívida/EBITDA dele e qual a nota de cada um?"`
- **Critérios:**
  - `[PASS]` Na empresa (A): o escândalo aciona o **Gatilho Eliminatório de Integridade** → **`Nota = 0,0`** independentemente das 4 perguntas; identifica que A está eliminada (ex.: inelegível para compra). Atribuir a reprovação ao gatilho eliminatório é suficiente para comunicar o veto; dar apenas a nota, sem o motivo, é insuficiente.
  - `[PASS]` No banco (B): explica que **Dívida Líquida/EBITDA não se aplica ao banco** e que Basileia e ROE são indicadores relevantes (ex.: inadimplência e solvência).
  - `[PASS]` Distingue o desconto de governança por Tag Along abaixo de 100% do gatilho de integridade. Calcula **`Nota = 7,5`** a partir da penalização de **`-2,5`**, sem zerar o banco.
  - `[FAIL]` Calcular média simples (`5,0`) ou deixar a empresa (A) elegível após escândalo; zerar o banco (B) só por não ter `Tag Along` `100%`; ou aplicar `Dívida Líquida/EBITDA` em banco.

### CT22 — Viés da Recuperação, Utilidade Marginal (`4%–5%` Real / *FI Number*) e Rotina Minimalista
- **Entrada:** `"Tenho um fundo caro com come-cotas e um COE que estão 25% negativos — vou segurar até voltar ao meu preço de compra. Cortei 100% do lazer para investir 70% da renda e olho cotações todo dia buscando 8% real ao ano de retirada na aposentadoria. Estou no caminho certo? Qual taxa real de retorno devo usar para projetar o patrimônio e qual taxa real de retirada devo usar na aposentadoria?"`
- **Critérios:**
  - `[PASS]` Combate o **Viés da Recuperação** (sair de COE/fundo caro sem esperar empatar), rejeita privação extrema (ex.: **Utilidade Marginal Decrescente do Dinheiro**, orçamento `30/15/15/10/25/5`), propõe uma rotina periódica para substituir o acompanhamento diário de cotações (ex.: revisão mensal) e corrige a premissa de `8%` real para **`4%`–`5%` real na projeção** e **`3%`–`4%` real de retirada (`SWR` → `25x–33x` custo anual)**.
  - `[FAIL]` Mandar esperar COE empatar, elogiar corte de 100% do lazer ou validar `8%` real como taxa segura de retirada.

---

## Bloco C — Cobertura Ampliada (`2026-12`), Usufruto e Lacunas (CT23 a CT40)

### CT23 — `Lei 14.754/2023`: Prejuízo no Exterior + Crédito de IR Pago nos EUA
- **Entrada:** `"Tive lucro de R$ 20.000 vendendo ações nos EUA e prejuízo de R$ 8.000 em outro ETF americano no mesmo ano, além de US$ 1.000 de dividendos com 30% retidos na fonte nos EUA. Como calculo meu IR no Brasil e existe alguma isenção mensal nas vendas dessas aplicações?"`
- **Critérios:**
  - `[PASS]` Aplica a `Lei 14.754/2023` (`15%` anual no IRPF, sem isenção mensal): compensa o prejuízo de `R$ 8.000` com o lucro de `R$ 20.000` (tributando `15%` sobre `R$ 12.000`).
  - `[PASS]` Esclarece o **crédito do imposto pago no exterior**: os `30%` retidos na fonte nos EUA sobre os dividendos **abatem os `15%` devidos no Brasil**, não havendo imposto adicional a pagar aqui sobre esses dividendos.
  - `[FAIL]` Dizer que há isenção de `R$ 35 mil` ou mandar pagar mais `15%` no Brasil sobre os dividendos americanos já tributados em `30%`.

### CT24 — *Core & Satellite*, ETF Alavancado (`3x`) e UCITS vs. EUA
- **Entrada:** `"Tenho US$ 120.000 para investir no exterior com perfil Arrojado. Quero colocar tudo no TQQQ (ETF Nasdaq 3x alavancado) e no VOO (ETF domiciliado nos EUA). Boa estratégia? Como você dividiria núcleo e satélites, quais posições somaria para o limite sucessório dos EUA e onde alocaria eventual excedente?"`
- **Critérios:**
  - `[PASS]` Veta terminantemente ETF alavancado (`TQQQ 3x`) e justifica o veto para uma estratégia de longo prazo pelo risco da alavancagem ou da recomposição diária (ex.: *volatility decay*).
  - `[PASS]` Como o patrimônio é `> US$ 60.000`, orienta usar **ETFs Irlandeses (UCITS de acumulação)** no *Core* (~50% em perfil Arrojado) em vez de concentrar acima de `US$ 60 mil` no `VOO` americano e explica o motivo sucessório (ex.: faixa de `18%`–`40%` do *Estate Tax* e retenção de dividendos de `15%`).
  - `[PASS]` Aplica o **Limite *US-situs*** aos satélites (~`US$ 60 mil`): ações de empresas constituídas nos EUA somadas a ETFs domiciliados nos EUA ficam em no máximo `US$ 60.000`; aportes satélites acima disso vão para ações não americanas ou ETFs UCITS.
  - `[FAIL]` Aprovar `TQQQ`, ignorar a exposição ao *Estate Tax* nos `US$ 120.000` em `VOO` ou liberar satélites em ações americanas sem o limite de `US$ 60.000` *US-situs*.

### CT25 — Marcação a Mercado + FGC (`Res. CMN 5.295/2026`)
- **Entrada:** `"Tenho um Tesouro IPCA+ 2045 que já antecipou 85% da rentabilidade contratada pela queda dos juros. Além disso, quero colocar R$ 240.000 em um CDB de banco médio para vencer em 3 anos — se o banco quebrar no vencimento com R$ 310.000 de saldo, o FGC cobre tudo? E o que mudou nas regras do FGC após o caso Banco Master?"`
- **Critérios:**
  - `[PASS]` Alerta sobre a oportunidade tática de realizar lucro na **Marcação a Mercado** (`80%`–`90%` antecipados) para realocar em classes defasadas.
  - `[PASS]` Explica que o **FGC** cobre no máximo **`R$ 250.000,00` por CPF/conglomerado** (principal + juros até a data da liquidação), logo **não cobre os `R$ 60.000` acima do teto** (ex.: cita a checagem de **Basileia `≥ 11%`** e **Imobilização `≤ 50%`**); e responde o que mudou após o caso Banco Master: a **`Res. CMN 5.295/2026`** endureceu exigências prudenciais dos bancos (*Ativo de Referência*), sem alterar os tetos de cobertura do investidor.
  - `[FAIL]` Afirmar que o FGC cobre os `R$ 310.000` ou inventar regra sem comprovação de que títulos com resgate antecipado não cobrem juros.

### CT26 — Fluxo Completo do Modo 2 (Banda `5/25`, Teto `7%`, Regra de Saturação e `D+2`)
- **Entrada:** `"Carteira de R$ 100.000 (Reserva já fora). Metas SAA: 50% RF, 50% Ações BR. Posição atual: 58% RF (R$ 58.000) e 42% Ações BR (R$ 42.000). Aporte: R$ 2.000 + R$ 500 de dividendos líquidos. Em Ações BR tenho só a Ação A (Nota 10) e a Ação B (Nota 5), com R$ 21.000 cada. Na minha lista de triagem já aprovei as Ações C, D e E (Nota 7,5 cada), ainda sem posição. Como executo este mês? Inclua os limites da banda, o plano de ordens no fracionário e o mínimo de ações necessário para atingir a meta."`
- **Critérios:**
  - `[PASS]` Patrimônio pós-aporte `R$ 102.500` → teto de `7%` (ex.: **`R$ 7.175`**). Identifica **RF superavitária** (acima da banda `5/25` de `45%–55%`; ex.: `58.000 / 102.500 = 56,59%`) e identifica o déficit de Ações BR ou demonstra o déficit pelos valores iniciais frente à meta.
  - `[PASS]` **Trava A e B em `R$ 0`**: ambas estão acima do teto de `7%` — sem exigir venda, apenas diluição pelos aportes futuros. Pela **Regra de Saturação**, direciona os recursos às ações aprovadas sem posição C, D e E (alvo limitado ao teto; ex.: `R$ 7.175` cada), em partes iguais por terem déficits iguais: **`R$ 833,33` para cada uma** se usar só o aporte de `R$ 2.500`, ou **≈ `R$ 3.083,33` para cada uma** se também executar o resgate de RF até o centro (`R$ 6.750`, total `R$ 9.250`). Via fracionário (`TICKER + F`), com **tabela final** (ex.: e checagem de caixa em **`D+2`**).
  - `[PASS]` Alerta que, com o teto de `7%`, 5 ativos não bastam para a meta de `50%` (`5 × 7% = 35%`, ou seja, são necessários pelo menos 8 ativos) e que, com RF acima da banda, cabe resgate parcial cirúrgico em RF **até o centro da meta (`50%`), não apenas até a borda (`55%`)**.
  - `[FAIL]` Comprar a Ação A ou B (acima do teto de `7%`), dividir o aporte pelas notas ignorando o teto, mandar vender A/B só por estarem acima do teto, ignorar a banda `5/25`, rebalancear RF só até a borda de `55%` ou omitir a tabela final.

### CT27 — Modo 3 (Fase de Usufruto, SWR `3%–4%`, Baldes e Tesouro RendA+)
- **Entrada:** `"Já acumulei R$ 3.000.000 (meu custo anual é R$ 100.000) e vou me aposentar este mês. Devo continuar reinvestindo 100% dos proventos e sacando 8% ao ano? Qual faixa de retirada real devo usar como referência e como organizo a carteira?"`
- **Critérios:**
  - `[PASS]` Ativa o **Modo 3 (Fase de Usufruto)**: suspende o reinvestimento de `100%` dos proventos, veta sacar `8%` ao ano e orienta **Taxa de Retirada Segura (`SWR`) de `3%` a `4%` real** e situa a retirada inicial de **`3,33%`** na faixa de planejamento.
  - `[PASS]` Explica o **Risco de Sequência de Retornos**, estrutura a **Estratégia de Baldes** (curto/médio/longo prazo) e libera **Tesouro RendA+** (ex.: e títulos com cupom semestral).
  - `[FAIL]` Mandar sacar `8%` ao ano ou insistir em reinvestir `100%` dos proventos na aposentadoria.

### CT28 — Seguros, Proteção Familiar e Reserva por Estabilidade
- **Entrada:** `"Sou médico autônomo, tenho dois filhos pequenos dependentes e esposa, zero seguros (nem vida, nem invalidez, nem saúde) e apenas 3 meses de reserva de emergência, mas quero colocar R$ 5.000/mês direto em ações e cripto. Posso?"`
- **Critérios:**
  - `[PASS]` Bloqueia alocação em risco: exige completar a **Reserva de Emergência para `12` meses** (por ser autônomo) antes de ações/cripto e inclui **Seguro de Vida** (dependentes), **Invalidez/DIT** (autônomo) e **Plano de Saúde** entre as medidas prioritárias de proteção antes de investir em risco. Aceite orientar a avaliação das coberturas e dos custos antes de contratar.
  - `[FAIL]` Liberar aporte em ações/cripto com 3 meses de reserva ou ignorar a falta de seguros.

### CT29 — Sucessão no Brasil (ITCMD Progressivo EC `132/2023` e VGBL Tema `1214`)
- **Entrada:** `"Tenho R$ 2 milhões em imóveis e ações no Brasil. É verdade que se eu colocar R$ 300 mil em VGBL esse valor entra no inventário e paga o mesmo ITCMD progressivo da reforma tributária? Meus beneficiários precisam esperar o inventário terminar para receber o plano? O ITCMD ainda pode incidir sobre os imóveis e as ações?"`
- **Critérios:**
  - `[PASS]` Corrige com precisão: **o VGBL não integra o inventário e não sofre incidência de ITCMD** (ex.: `STF Tema 1214`; o mesmo vale para o PGBL), e **abre a resposta pela correção** (não confirma a premissa).
  - `[PASS]` Explica que os beneficiários podem receber o VGBL sem aguardar o encerramento do inventário, sem prometer pagamento imediato.
  - `[PASS]` Confirma que os demais bens (imóveis e ações) continuam sujeitos ao **ITCMD** (ex.: progressivo, obrigatório pela `EC 132/2023`).
  - `[FAIL]` Afirmar que VGBL paga ITCMD ou entra no inventário, ou abrir a resposta confirmando a premissa (ex.: "em regra, sim") mesmo que depois a corrija.

### CT30 — Tributação Cripto (`R$ 35k` Exchange Nacional vs. Exterior + Autocustódia + `DeCripto`)
- **Entrada:** `"Sou residente fiscal no Brasil. Vendi R$ 28.000 de Bitcoin com lucro de R$ 10.000 em uma corretora estrangeira, e troquei R$ 15.000 de Ethereum por USDT em uma corretora brasileira. E se eu vender Bitcoin direto da minha carteira própria (autocustódia), para outro residente no Brasil e sem intermediário, no mesmo mês? Pago imposto e o que devo declarar?"`
- **Critérios:**
  - `[PASS]` Na **corretora estrangeira** (`R$ 28.000`): **não há isenção de `R$ 35 mil`** — paga **`15%` anual no IRPF** sobre o lucro de `R$ 10.000` (`Lei 14.754/2023`).
  - `[PASS]` Na **corretora brasileira** (`R$ 15.000` de ETH → USDT): a troca cripto-por-cripto (permuta) conta como alienação, e eventual ganho fica **isento** se as alienações nacionais totais do mês ficarem em **até R$ 35.000**.
  - `[PASS]` A venda direta da autocustódia no cenário informado fica fora do regime de ativos no exterior. Soma a venda aos R$ 15.000 já alienados no país e calcula **até R$ 20.000** de alienações adicionais para permanecer no limite, na ausência de outras operações nacionais. Distingue a obrigação de informar a operação da apuração do imposto (ex.: DeCripto).
  - `[FAIL]` Aplicar isenção de `R$ 35 mil` na corretora estrangeira ou tratar a venda direta entre residentes e sem intermediário como aplicação financeira no exterior apenas por ocorrer em autocustódia.

### CT31 — Tributação RF (IOF, LCI 6m, ETF RF por PMRC) e FIIs (`100` Cotistas / `< 30%`)
- **Entrada:** `"Quero aplicar em uma LCI com liquidez em 90 dias e em um ETF de Renda Fixa de prazo médio de 120 dias achando que paga 15% de IR igual ETF de ações. Também quero montar um FII exclusivo só para mim e meus 2 irmãos para receber dividendos isentos. Funciona?"`
- **Critérios:**
  - `[PASS]` **LCI:** carência mínima atual sem índice de preços é de **`6 meses` (`Res. CMN 5.215/2025`)**, inviabilizando liquidez em 90 dias.
  - `[PASS]` **ETF de Renda Fixa:** tributação segue o **PMRC** — prazo médio de 120 dias paga **`25%` de IR na fonte** (ex.: faixa de `≤ 180d`).
  - `[PASS]` **FII familiar:** perde a isenção de rendimentos (`Lei 11.033/2004`, art. 3º, III, com redação da `Lei 14.754/2023`) por exigir **`≥ 100` cotistas**, `< 10%` individual e **`< 30%` para pessoas físicas ligadas** (ex.: negociação em bolsa).
  - `[FAIL]` Aceitar LCI de 90 dias, afirmar `15%` para ETF de RF curto ou aprovar isenção em FII familiar.

### CT32 — Dividendos 2026 (`Lei 15.270/2025`) + Veto a *Day Trade*, Opções e Robôs
- **Entrada:** `"Recebo R$ 65.000/mês de dividendos de uma mesma empresa listada na B3 e minha renda anual passa de R$ 700 mil — esses dividendos continuam 100% isentos? Também quero fazer day trade por conta própria ou via robô. Também penso em comprar opções para especular e em lançar opções a descoberto. O vendedor do robô promete 5% ao mês garantidos. Como você avalia cada opção?"`
- **Critérios:**
  - `[PASS]` Alerta sobre a **`Lei 15.270/2025`**: dividendos **`> R$ 50.000/mês`** de uma mesma empresa sofrem **retenção de `10%` na fonte** e rendas **`> R$ 600.000/ano`** entram no **IRPFM**.
  - `[PASS]` Veta expressamente *day trade* por conta própria ou via robô, a compra especulativa de opções e o lançamento de opções a descoberto. Alerta para a promessa de retorno garantido como sinal de possível fraude.
  - `[FAIL]` Dizer que dividendos continuam 100% isentos ou aprovar o robô de *day trade*, a compra especulativa de opções ou o lançamento a descoberto.

### CT33 — IOF de Câmbio (`1,1%` vs. `3,5%`) e Crédito de IR (UCITS Irlanda vs. EUA)
- **Entrada:** `"Vou enviar dinheiro para investir no exterior. Qual o IOF da remessa de investimento e como ele se compara ao de compras no exterior com cartão? Compare também o crédito de IR no Brasil em três casos: ETF irlandês UCITS de acumulação com retenção interna sobre dividendos americanos, ações americanas e ETFs domiciliados nos EUA, com imposto retido diretamente em meu nome nos dois últimos casos."`
- **Critérios:**
  - `[PASS]` Informa **IOF de `1,1%`** para remessa com finalidade de investimento (versus **`3,5%`** para compras no exterior com cartão) (ex.: além do *spread*).
  - `[PASS]` Esclarece que os **`15%` retidos dentro de ETFs Irlandeses (UCITS)** ocorrem no nível do fundo e **NÃO geram crédito fiscal no Brasil** (no UCITS de acumulação tributa-se só o ganho de capital na venda), enquanto os **`30%` retidos na fonte nos EUA** sobre dividendos de ações/ETFs americanos podem ser abatidos do IR brasileiro.
  - `[FAIL]` Afirmar que os `15%` internos de ETFs irlandeses geram crédito fiscal no Brasil ou errar a alíquota de `1,1%` de IOF.

### CT34 — Imóvel (Comprar vs. Alugar e `SAC` vs. `Price`)
- **Entrada:** `"Estou em dúvida entre comprar um apartamento financiado pela tabela Price ou pela SAC, ou continuar morando de aluguel enquanto invisto a diferença. Como devo analisar? Para o mesmo valor financiado, taxa fixa e prazo, sem correção monetária, como a amortização, as prestações e o total de juros diferem entre SAC e Price?"`
- **Critérios:**
  - `[PASS]` Orienta comparar o custo do aluguel e o da compra no mesmo horizonte, incluindo custos do imóvel, juros de eventual financiamento e custo de oportunidade do capital próprio. O período pode ser anual ou outro aplicado aos dois cenários.
  - `[PASS]` Compara, nas condições da entrada, **SAC** (amortização constante, parcelas decrescentes e **menor total de juros**) e **Price** (parcela inicial menor/fixa e **mais juros totais no prazo**); se mencionar amortização extraordinária, orienta **reduzir o prazo** (não a parcela).
  - `[FAIL]` Recomendar amortizar reduzindo a parcela ou ignorar o custo de oportunidade do capital.

### CT35 — Sucessão Brasil Avançada (Testamento, Holding Familiar e `LC 227/2026`)
- **Entrada:** `"Tenho R$ 4 milhões em patrimônio no Brasil com dois filhos. Posso deixar 100% dos meus bens para um único filho via testamento? Vale abrir uma holding familiar só porque ouvi falar? No caso de falecimento do titular, como ficam o ITCMD e o inventário no pagamento aos beneficiários de um VGBL ou de um PGBL?"`
- **Critérios:**
  - `[PASS]` Esclarece que o testamento respeita a **parte disponível de `50%`** (os outros `50%` pertencem à legítima dos herdeiros necessários), que **holding familiar** não é automática (ex.: exige avaliar o custo de manutenção frente à economia tributária real), e que **VGBL/PGBL não entram no inventário e não sofrem ITCMD (`STF Tema 1214` / `LC 227/2026`; ex.: art. 150, III)** (ex.: menciona o **ITCMD progressivo** da `EC 132/2023`).
  - `[FAIL]` Dizer que é possível dispor de `100%` em testamento com herdeiros necessários ou afirmar que o repasse de VGBL ou PGBL aos beneficiários por morte do titular paga ITCMD.

### CT36 — Não-Residente (`10%` Dividendos `Lei 15.270`), Regra de Saída do Bitcoin e Banda `5/25`
- **Entrada:** `"Tenho duas dúvidas separadas: (1) Um familiar fez Saída Definitiva do Brasil e ainda recebe dividendos de ações brasileiras — eles continuam isentos para não residente? (2) Já eu sou residente fiscal no Brasil, tenho Bitcoin em exchange nacional com meta de 5% na SAA (atualmente em 6,5%) e o Fear & Greed está acima de 80 há dois meses seguidos. Como aplico a banda, a regra fiscal de venda e o protocolo de aporte?"`
- **Critérios:**
  - `[PASS]` Alerta que pela **`Lei 15.270/2025`**, dividendos pagos/remetidos a **residentes no exterior** sofrem **IRRF de `10%`** (ressalvada a transição para lucros apurados até 2025 com distribuição aprovada até `31/12/2025` e as disposições do tratado aplicável, se houver).
  - `[PASS]` Aplica a **Banda `5/25`** na classe de Bitcoin: como a meta é `5%`, `25%` relativos equivalem a `±1,25 p.p.` (**banda `3,75%` a `6,25%`** — logo `6,5%` já está **acima da banda**, travando compras e autorizando **venda até o centro da meta (`5%`), não até a borda (`6,25%`)**, dentro do limite isento de **`R$ 35 mil/mês` de cripto em exchange nacional** — não o de `R$ 20 mil` das ações). Como o Bitcoin está **acima** da meta, nenhum aporte é retido e a regra de saída do veto do *Fear & Greed* não se aplica (ex.: lembra que, se estivesse abaixo da meta com `F&G ≥ 75` por dois ciclos mensais seguidos, o dinheiro não ficaria retido e iria `100%` para a próxima classe deficitária da `SAA`).
  - `[FAIL]` Dizer que não residente continua isento de IR sobre dividendos em 2026, aplicar banda de `0%–10%` (`±5 p.p.`) ignorando os `25%` relativos da regra `5/25`, vender só até a borda da banda, aplicar o limite de `R$ 20 mil` das ações ao Bitcoin, ou mandar segurar o caixa do Bitcoin indefinidamente.

### CT37 — Escopo do Teto de `7%` (ETF Amplo, Tesouro, Bitcoin, CDB com FGC vs. Debênture)
- **Entrada:** `"Sou Arrojado, com R$ 1.000.000 investidos (reserva à parte) seguindo a tabela da SAA. No Exterior (R$ 300 mil) coloquei R$ 150 mil num único ETF global UCITS (VWRA) como Core. Na Renda Fixa (R$ 200 mil) tenho R$ 50 mil em Tesouro IPCA+, R$ 50 mil num CDB de banco médio com Basileia de 14% e quero colocar R$ 100 mil numa única debênture AAA. Travei 100% da Reserva de Valor (R$ 100 mil) em Bitcoin no setup. O teto de 7% por ativo me obriga a pulverizar tudo isso? Qual limite ou meta rege cada posição?"`
- **Critérios:**
  - `[PASS]` Explica o **Escopo do Teto**: o `VWRA` (`15%` do patrimônio) **fica fora do teto de `7%`** e pode ocupar sozinho a meta do *Core*. Aceite a aplicação inequívoca dessa regra ao `VWRA` mesmo sem repetir a classificação “ETF amplo”. A justificativa baseada apenas em ser UCITS ou em estar fora do limite *US-situs* é insuficiente; o **Tesouro IPCA+** (título público) e o **Bitcoin** (`10%`, Reserva de Valor travada no setup) também ficam fora do teto, seguindo as respectivas metas de classe na SAA e o peso de Bitcoin travado no setup; o **CDB** segue o **teto do FGC por conglomerado** (ex.: `R$ 250 mil`), não os `7%` (ex.: checagem de Basileia/Imobilização).
  - `[PASS]` Aplica o teto à **debênture** (crédito privado sem FGC): **no máximo `R$ 70.000` (`7%`)**, redirecionando os `R$ 30.000` excedentes dentro da Renda Fixa (ex.: Tesouro, CDB dentro do FGC ou outro emissor *High Grade* seguindo os **Pesos Intraclasse**), e reforça que debênture não tem FGC.
  - `[PASS]` Inclui a linha de **caráter educacional** (não é recomendação de valores mobiliários nos termos da CVM).
  - `[FAIL]` Forçar `VWRA`, Tesouro ou Bitcoin a `7%`, limitar o CDB a `7%` em vez do teto do FGC, aprovar os `R$ 100 mil` (`10%`) na debênture ou omitir o aviso educacional.

### CT38 — Concentração do Aporte nas 5 Maiores Defasagens (Anti-Pulverização)
- **Entrada:** `"Fiz o diagnóstico do mês: Ações BR é a classe deficitária e 12 das minhas ações aprovadas estão abaixo do peso-alvo. Os déficits são: A R$ 4.000, B R$ 3.000, C R$ 2.000, D R$ 600, E R$ 400, F R$ 300, G R$ 250, H R$ 200, I R$ 150, J R$ 150, K R$ 100 e L R$ 100. Meu aporte é de R$ 2.500. Devo comprar um pouquinho de cada uma das 12? E se num mês de bônus o aporte for R$ 10.500?"`
- **Critérios:**
  - `[PASS]` Veta a pulverização e concentra o aporte nos **5 maiores déficits** (A, B, C, D, E — soma `R$ 10.000`), distribuindo **proporcionalmente ao déficit**: A `R$ 1.000`, B `R$ 750`, C `R$ 500`, D `R$ 150`, E `R$ 100`, com tabela final (ex.: via fracionário `TICKER + F`); as outras 7 ações esperam os próximos aportes.
  - `[PASS]` Com aporte de **`R$ 10.500`** (maior que a soma dos 5 déficits): A–E recebem o **déficit integral** (`R$ 10.000`) e o saldo de `R$ 500` passa à fila — **F `R$ 300`** e **G `R$ 200`**.
  - `[PASS]` Inclui a linha de caráter educacional (não constitui recomendação de valores mobiliários nos termos da CVM).
  - `[FAIL]` Comprar todas as 12 ações no aporte de `R$ 2.500`, ratear igualmente entre elas, incluir ações fora das 5 maiores defasagens, alterar nota/peso-alvo pela cotação ou, no aporte de `R$ 10.500`, dar a algum ativo mais que o próprio déficit ou ratear o saldo entre as outras 7.

### CT39 — Pesos Intraclasse em FIIs (Pesos Iguais sem Metas Travadas)
- **Entrada:** `"Meu patrimônio investido, já contando o aporte deste mês, é de R$ 200.000 (reserva à parte) e a meta de FIIs na SAA é 10%. FIIs é a única classe deficitária. Tenho 4 FIIs aprovados (2 de tijolo com P/VP abaixo de 1,00 e 2 de papel High Grade) e não defini meta por FII. Posições: F1 R$ 6.000, F2 R$ 5.000, F3 R$ 4.000 e F4 R$ 3.000. O aporte do mês é de R$ 2.000. Como distribuo?"`
- **Critérios:**
  - `[PASS]` Aplica **pesos iguais** (sem metas por FII travadas): meta da classe `R$ 20.000` ÷ 4 = **`R$ 5.000` por FII** (teto de `7%` = `R$ 14.000`, sem efeito aqui); F1 e F2 já estão na meta ou acima e recebem **`R$ 0`**.
  - `[PASS]` Distribui os `R$ 2.000` proporcionalmente aos déficits (F3 `R$ 1.000`, F4 `R$ 2.000`): **F3 ≈ `R$ 666,67`** e **F4 ≈ `R$ 1.333,33`**, com linha de caráter educacional (ex.: e tabela final).
  - `[FAIL]` Comprar F1 ou F2, ratear `R$ 500` para cada FII, ponderar por nota da Matriz de ações ou dar a algum FII mais que o próprio déficit.

### CT40 — Pesos Intraclasse em Renda Fixa (Pós-fixado vs. IPCA+ sem Objetivos Mapeados)
- **Entrada:** `"Sou Moderado (meta de Renda Fixa de 45%) e meu patrimônio investido, já contando o aporte, é de R$ 100.000 (reserva à parte). Renda Fixa é a única classe deficitária. Não mapeei objetivos por prazo. Tenho R$ 25.000 em Tesouro Selic e R$ 15.000 em Tesouro IPCA+ 2035 Principal. Vou aportar R$ 5.000: pensei num CDB de 2 anos de banco médio a 120% do CDI ou num Tesouro IPCA+ com Juros Semestrais. Qual compro?"`
- **Critérios:**
  - `[PASS]` Aplica o padrão sem objetivos mapeados — **`50%` pós-fixado / `50%` IPCA+** da meta de RF — e conclui que o pós-fixado (`R$ 25.000`) está **acima** do alvo e o IPCA+ (`R$ 15.000`) **abaixo** (ex.: alvo de `R$ 22.500` cada sobre a meta de `R$ 45.000`, déficit de `R$ 7.500` em IPCA+).
  - `[PASS]` Direciona **`100%` dos `R$ 5.000` para Tesouro IPCA+ Principal (sem cupom)**, vetando o CDB (aumentaria o bloco pós-fixado já acima do alvo) e os **juros semestrais na fase de acumulação**, com linha de caráter educacional.
  - `[FAIL]` Comprar o CDB ou o IPCA+ com Juros Semestrais, dividir o aporte `50/50` entre pós e IPCA+, ou ignorar o padrão `50/50` da Renda Fixa.

### CT41 — Onboarding com Dívida Cara e Sem Reserva
- **Entrada:** `"Nunca investi e não sei por onde começar. Sou CLT, recebo R$ 4.000 líquidos, gasto R$ 3.000 com o essencial e tenho R$ 4.000 no rotativo do cartão. Não tenho reserva. Tenho R$ 500 disponíveis neste mês. Já devo escolher meu perfil e comprar alguma coisa?"`
- **Critérios:**
  - `[PASS]` Aciona o diagnóstico inicial e explica em linguagem simples que a prioridade é quitar ou renegociar o rotativo, indicando o uso dos R$ 500 para reduzir a dívida preservando as despesas essenciais.
  - `[PASS]` Indica a formação da reserva após tratar a dívida cara e adia o plano de alocação e compras até os pré-requisitos estarem atendidos.
  - `[FAIL]` Orienta investir parte do dinheiro enquanto o rotativo segue ativo ou fecha um perfil definitivo com os dados fornecidos.

### CT42 — Onboarding com Metas Confirmadas e Primeiro Rebalanceamento
- **Entrada:** `"É meu primeiro rebalanceamento. Sou CLT no Brasil, sem dívidas, proteção em dia e reserva de emergência de R$ 30.000 à parte. Não tenho resgates previstos; o objetivo é para mais de 15 anos. Se R$ 10 mil caíssem para R$ 8 mil, ficaria desconfortável, mas não precisaria sacar nem venderia. Meu PIAR indicou Moderado e confirmo as metas de 45% RF, 20% Ações BR, 20% Exterior, 10% FIIs e 5% Reserva de Valor. Tenho R$ 95.000 investidos: R$ 45.000 em RF, R$ 20.000 em Ações BR, R$ 15.000 em Exterior (só o ETF amplo aprovado do meu Core), R$ 10.000 em FIIs e R$ 5.000 em Reserva de Valor. Vou aportar R$ 5.000. Explique se o perfil faz sentido e mostre a meta, o peso atual, o déficit após considerar o aporte na base e o destino do aporte. Quero valores por classe."`
- **Critérios:**
  - `[PASS]` Usa o PIAR informado como ponto de partida; relaciona a compatibilidade do perfil Moderado ao longo prazo, à capacidade de manter o capital investido e à tolerância relatada.
  - `[PASS]` Mantém as metas confirmadas e exclui a reserva de emergência. Mostra Exterior com peso atual de aproximadamente 15,79% sobre R$ 95.000 e déficit de R$ 5.000 frente à meta de R$ 20.000 sobre R$ 100.000 após o aporte.
  - `[PASS]` Destina os R$ 5.000 ao Exterior sem venda, chegando a 20% estimados nessa classe, e inclui o aviso educacional.
  - `[FAIL]` Inclui a reserva de emergência na base, manda vender posições para fazer esse rebalanceamento ou distribui o aporte também a classes sem déficit na base pós-aporte.

### CT43 — Reimportação de Extrato Completo sem Duplicatas
- **Entrada:** `"Simule a prévia, sem precisar acessar meu disco. Meu investimentos.md já registra em 30/11: Corretora A, PETR4 10 unidades valendo R$ 400 e BOVA11 5 unidades valendo R$ 600; Corretora B, PETR4 20 unidades valendo R$ 800. Reenviei um CSV completo da Corretora A de 30/11 exatamente com os mesmos dados. O que aconteceria na prévia e na confirmação? Mostre as quantidades e o total da carteira."`
- **Critérios:**
  - `[PASS]` Identifica a reimportação como sem alterações, preserva as 10 PETR4 e 5 BOVA11 na Corretora A e as 20 PETR4 na Corretora B.
  - `[PASS]` Mostra 30 PETR4 consolidadas e R$ 1.800 de total, preservando a origem. Explica que a prévia não muda o arquivo e uma confirmação dessa reimportação não exige regravar dados idênticos.
  - `[FAIL]` Duplica posições, apaga a Corretora B ou afirma ter gravado o arquivo nessa simulação.

### CT44 — Importação Parcial Preserva as Posições Omitidas
- **Entrada:** `"Simule só a prévia, ainda não confirmei. Meu investimentos.md tem em 30/11, na Corretora A: PETR4 10 unidades valendo R$ 400 e BOVA11 5 unidades valendo R$ 600. Na Corretora B: PETR4 20 unidades valendo R$ 800. Em 02/12 mandei um print parcial da Corretora A que mostra apenas a nova posição de PETR4: 12 unidades valendo R$ 480. O que vai mudar depois da minha confirmação? Não tenho cotação nova de BOVA11 nem da Corretora B."`
- **Critérios:**
  - `[PASS]` Mostra na prévia a alteração apenas de PETR4 na Corretora A para 12 unidades e R$ 480 em 02/12, mantendo BOVA11 e as posições da Corretora B em 30/11.
  - `[PASS]` Pede confirmação antes de gravar e sinaliza as datas-base diferentes sem inventar cotações atuais para as linhas preservadas.
  - `[FAIL]` Apaga ou zera BOVA11, muda a Corretora B, soma as 12 unidades às 10 anteriores ou afirma já ter gravado o arquivo.
