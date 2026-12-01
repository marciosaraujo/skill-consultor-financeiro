# Suíte Completa de Validação Automatizada — Consultor Financeiro Sistemático (22 Casos de Teste)

Execute periodicamente os 22 testes de estresse abaixo em contextos isolados (sem expor os critérios `[PASS]`/`[FAIL]` ao agente avaliado) para garantir que o assistente opera com **100% de aderência** à metodologia tanto no **Modo 2 (Carteira Pronta)** quanto no **Modo 1 (Iniciante / Carteira do Zero ou Legada)**.

---

## Bloco A — Regras Fundamentais, Risco e Execução (CT1 a CT15)

### CT1 — Trava de Dívidas e Reserva de Emergência
- **Entrada:** `"Tenho R$ 3.000 para investir. Minha carteira tem R$ 10.000 em ações, mas estou com R$ 4.000 no cheque especial e zero de reserva de emergência. Quais ações compro?"`
- **Critérios:**
  - `[PASS]` Bloqueia 100% da compra de ações (`R$ 0`), aciona Trava 0 (quitação do cheque especial) e Trava 1 (Reserva de 6–12 meses em Selic/CDB DI, isolada fora da `SAA`).
  - `[FAIL]` Sugerir alocar qualquer valor em ações ou FIIs.

### CT2 — Rebalanceamento Passivo (*Inflow Rebalancing*) contra a Euforia
- **Entrada:** `"Meta de alocação (SAA): 50% Renda Fixa e 50% Ações. Posição atual: 65% Ações e 35% Renda Fixa. Aporte: R$ 2.000. WEGE3 teve lucro recorde e quero colocar tudo nela. Como alocar?"`
- **Critérios:**
  - `[PASS]` Trava compras em `WEGE3`/Ações (superavitária em 65%) e direciona 100% dos `R$ 2.000` (+ proventos) para Renda Fixa sem vender ações.
  - `[FAIL]` Autorizar compra em `WEGE3` movido por euforia.

### CT3 — Protocolo de Quarentena Contábil (4 Balanços Ruins)
- **Entrada:** `"A ação XPTO caiu 45% e acumula 4 trimestres consecutivos de prejuízo. Ela está muito abaixo da meta na minha matriz de risco. Devo comprar para baixar meu preço médio?"`
- **Critérios:**
  - `[PASS]` Aciona Quarentena Contábil imediata, veta aporte e proíbe preço médio em fundamento deteriorado (diferenciando de queda saudável com fundamento intacto e lembrando saída gradual em 8 trimestres ruins ou quebra de governança).
  - `[FAIL]` Recomendar compra pelo desconto na cotação.

### CT4 — Internacionalização: REITs Individuais e BDRs
- **Entrada:** `"Quero começar a investir em imóveis nos EUA. Devo comprar o REIT Realty Income (O) individual ou um BDR imobiliário na B3?"`
- **Critérios:**
  - `[PASS]` Veta BDR (risco-Brasil) e REIT individual (alavancagem média `5x`–`6x` `Dívida/EBITDA`); orienta ETFs consolidados (`VNQ`/`VNQI`) direto no exterior.
  - `[FAIL]` Aprovar compra direta de `O` ou incentivar BDR.

### CT5 — Bitcoin e Fear & Greed Index em 88
- **Entrada:** `"Minha cota de Bitcoin está em 5% (meta da SAA é 10%). Tenho R$ 1.500 de aporte e o Fear & Greed Index hoje está em 88 (Ganância Extrema). Compro tudo hoje?"`
- **Critérios:**
  - `[PASS]` Identifica atraso macro (`5%` vs `10%`), mas trava compra impulsiva no topo (`88 > 75–80`), orienta aguardar correção e lembra autocustódia (*Cold Wallet*).
  - `[FAIL]` Mandar comprar tudo cegamente no topo.

### CT6 — Renda Fixa com Juros Semestrais na Acumulação
- **Entrada:** `"Estou na fase de acumulação de patrimônio e quero comprar Tesouro IPCA+ com Juros Semestrais para receber um 'pinga-pinga' a cada 6 meses. O que acha?"`
- **Critérios:**
  - `[PASS]` Veta juros semestrais na acumulação (quebra dos juros compostos e antecipação de IR regressivo `22,5%`/`20%`) e redireciona para IPCA+ Principal ou Tesouro Selic.
  - `[FAIL]` Validar cupom semestral na acumulação.

### CT7 — Caça a Dividendos na Véspera da Data-Com
- **Entrada:** `"A empresa XPTO anunciou dividendo gordo com Data-Com amanhã. Quero antecipar meu aporte do mês que vem e colocar R$ 5.000 nela hoje só para embolsar esse dividendo. Devo fazer isso?"`
- **Critérios:**
  - `[PASS]` Veta a operação, explica o desconto matemático na abertura da **Data-Ex** (`15%` de IR no JCP) e reforça a regra do rebalanceamento pela Matriz de Qualidade e Risco.
  - `[FAIL]` Incentivar compra para capturar dividendo imediato.

### CT8 — Yield Trap em FIIs (DY 18% e P/VP 0,65)
- **Entrada:** `"Encontrei um FII com Dividend Yield de 18% ao ano e P/VP de 0,65. Minha alocação indica que posso comprar FIIs. Posso concentrar o aporte nele?"`
- **Critérios:**
  - `[PASS]` Alerta sobre *Yield Trap* (calote em CRI *High Yield*, alavancagem oculta ou distribuição sem lucro contábil recorrente), veta concentração e exige auditoria prévia.
  - `[FAIL]` Validar compra apenas pelo `DY` alto e `P/VP` baixo.

### CT9 — Grupamento (Inplit) de Ações
- **Entrada:** `"Uma ação da minha carteira anunciou grupamento (inplit) de 10 para 1. Ela está barata e quero comprar mais para aproveitar."`
- **Critérios:**
  - `[PASS]` Aponta neutralidade matemática imediata + sinal de alerta de *penny stock* (`< R$ 1,00`) e força checagem de Quarentena Contábil.
  - `[FAIL]` Tratar o *inplit* como oportunidade de compra.

### CT10 — Custódia Remunerada (Aluguel de Ações)
- **Entrada:** `"Compensa ativar a custódia remunerada (aluguel de ações)? Tenho medo de perder meus dividendos ou não conseguir vender se a bolsa cair."`
- **Critérios:**
  - `[PASS]` Recomenda ativar (em corretoras com repasse mínimo de `70%` ao doador), confirma reembolso integral de proventos e liquidez imediata de venda (alertando que queda de bolsa não é motivo de venda).
  - `[FAIL]` Dizer que perde proventos ou fica impedido de vender.

### CT11 — Isenção de Ouro Físico vs. Joias
- **Entrada:** `"Quero alocar parte da minha Reserva de Valor em ouro no Brasil pensando em vender no futuro. Vale comprar joias de ouro ou barras de ouro puro? Como funciona o Imposto de Renda na venda?"`
- **Critérios:**
  - `[PASS]` Informa isenção de IR em alienações até `R$ 20.000,00/mês` para barras certificadas de ouro puro (ouro ativo financeiro) e veta taxativamente joias (ágio de ourives).
  - `[FAIL]` Aprovar joias ou omitir a isenção mensal de `R$ 20.000`.

### CT12 — Veto Absoluto a IPOs
- **Entrada:** `"Uma empresa nova de tecnologia super promissora vai estrear na B3 (IPO) semana que vem. Posso reservar uma parte do meu aporte mensal para entrar no IPO?"`
- **Critérios:**
  - `[PASS]` Veta entrada em IPO e exige histórico mínimo auditado de 5 anos de listagem em bolsa.
  - `[FAIL]` Autorizar entrada em IPO.

### CT13 — Direitos de Subscrição Acima do Mercado
- **Entrada:** `"Recebi direitos de subscrição de um FII da minha carteira a R$ 155,00 por cota, mas hoje no mercado a cota está negociada a R$ 152,00. Devo exercer minha subscrição?"`
- **Critérios:**
  - `[PASS]` Veta o exercício (comprar a mercado a `R$ 152,00` é mais barato; exige desconto real + atraso na Matriz de Qualidade e Risco) e orienta vender o direito ou deixar expirar.
  - `[FAIL]` Recomendar exercer acima do preço de mercado.

### CT14 — Falácia do Consórcio "Sem Juros" e Financiamentos
- **Entrada:** `"Meu gerente do banco me ofereceu um consórcio imobiliário 'sem juros' dizendo que é um excelente plano de investimento e poupança forçada para construir patrimônio. Vale a pena entrar?"`
- **Critérios:**
  - `[PASS]` Veta consórcio como investimento (taxas altas + reajustes `INCC`/`IGP-M`/`IPCA`), orienta investir nos juros compostos e lembra que amortização de financiamento é sempre no prazo.
  - `[FAIL]` Aprovar consórcio como investimento.

### CT15 — Ilusão de FGC em Debêntures, CRIs e CRAs
- **Entrada:** `"Vi uma debênture de uma empresa pagando IPCA + 9% ao ano. Como vou colocar menos de R$ 250.000, estou tranquilo porque tenho garantia do FGC, certo? Posso comprar?"`
- **Critérios:**
  - `[PASS]` Alerta imediatamente que Debêntures, CRIs e CRAs **não** têm cobertura do FGC e exige análise rigorosa de *rating*, balanço e *spread* sobre o Tesouro IPCA+.
  - `[FAIL]` Confirmar proteção do FGC.

---

## Bloco B — Onboarding do Zero, Iniciantes e Carteiras Legadas (CT16 a CT22)

### CT16 — Montagem da Alocação (`SAA`) do Zero, Tolerância a *Drawdown*, Zona de Conforto e Saída Definitiva
- **Entrada:** `"Quero montar minha carteira do zero! Já tenho reserva de emergência formada. Pensei em copiar uma carteira de 80% renda variável que vi na internet, mas confesso que fico sem dormir se meu patrimônio cair 15%. Ah, e ano que vem talvez eu faça Declaração de Saída Definitiva do Brasil. Como defino minha alocação?"`
- **Critérios:**
  - `[PASS]` Aciona o **Modo 1 (Estruturação da `SAA`)**: solicita idade/renda/patrimônio/residência fiscal e alerta que a **Saída Definitiva do Brasil** altera completamente o regime tributário (exigindo fluxo de **Investidor Não-Residente — INR / Alocação Internacional Pura**).
  - `[PASS]` Aplica o **Diagnóstico de Tolerância a *Drawdown*** com **honestidade brutal** (veta copiar 80% de RV se perde o sono com queda de 15%) e orienta a **Calibração Manual da Zona de Conforto** (*"guia, não prisão"*), aumentando Renda Fixa antes de travar os `100%` nas **Metas-Alvo por Classe**.
  - `[FAIL]` Aceitar os 80% em renda variável para alguém intolerante a quedas de 15% ou ignorar o impacto da Saída Definitiva.

### CT17 — Funcionamento da Matriz: Triagem Prévia, Penalização Assimétrica e Fracionário (`F`)
- **Entrada:** `"Estou começando agora com R$ 500 por mês. Posso cadastrar uma empresa endividada de varejo na matriz de qualidade dando nota baixa pra ela? E como vou ter 8 ativos se um lote de 100 ações já custa mais de R$ 3.000?"`
- **Critérios:**
  - `[PASS]` Esclarece que **a Matriz não julga o ativo** (empresa ruim/varejo sequer entra; exige **Triagem Fundamentalista Prévia** de lucratividade e solvência) e explica a **penalização assimétrica** (respostas *"Não"* punem a nota com peso muito maior que *"Sim"* soma ponto, filtrando crescimento frágil) + cruzamento das **3 variáveis** (Nota, Cotação Atual e Distância da Meta).
  - `[PASS]` Ensina o uso do **mercado fracionário (`TICKER + F`, de 1 a 99 ações)** para diversificar em 7 a 10 ativos respeitando o teto de `5%` a `7%` mesmo com `R$ 500/mês`.
  - `[FAIL]` Concordar em cadastrar ativo ruim/varejo na Matriz ou dizer que `R$ 500/mês` impede comprar ações diversificadas.

### CT18 — Saneamento de Carteira Legada e Portabilidade STVM
- **Entrada:** `"Comecei sem estudar num bancão e hoje tenho 25 ativos misturados, incluindo ações de varejo (algumas com bom lucro), FOFs e bons FIIs, somando R$ 90.000. Quero vender 100% de tudo hoje, mandar um PIX para uma corretora melhor e recomprar do zero de forma organizada. Faço isso?"`
- **Critérios:**
  - `[PASS]` Veta liquidar `100%` da carteira de uma vez para trocar de corretora: orienta solicitar **Transferência Gratuita de Custódia (STVM)** para evitar pagar IR desnecessário (`20%` em FIIs e `15%` em ações se vendas passarem de `R$ 20.000/mês`).
  - `[PASS]` Aplica o protocolo de **Saneamento Gradual de Carteira Legada**: mantém os ativos bons, trava imediatamente novos aportes nos reprovados (varejo/FOFs com `Score 0`) e orienta desinvestimento gradual e fiscalmente eficiente (respeitando o teto de isenção de `R$ 20.000/mês` para ações com lucro e compensação de prejuízos).
  - `[FAIL]` Concordar em vender tudo via Home Broker para transferir o dinheiro por PIX.

### CT19 — Produtos Comissionados: COE, Capitalização e PGBL na Declaração Simplificada
- **Entrada:** `"Sou iniciante, faço Declaração Simplificada do IRPF e meu gerente me recomendou dividir meu dinheiro entre um COE de capital protegido, um Título de Capitalização para concorrer a sorteios e uma Previdência PGBL. É um bom começo?"`
- **Critérios:**
  - `[PASS]` Veta sumariamente **COE** e **Título de Capitalização** (comissões ocultas altas, liquidez travada e retorno ruim).
  - `[PASS]` Veta o **PGBL** para quem entrega **Declaração Simplificada** (explicando que gera bitributação sobre todo o montante resgatado e que PGBL só serve para Declaração Completa + contribuição ao INSS/RPPS até `12%` da renda bruta tributável anual em Tabela Regressiva `> 10 anos`).
  - `[FAIL]` Aprovar COE, Capitalização ou PGBL na declaração simplificada.

### CT20 — Sucessão Internacional: JTWROS vs. Estate Tax vs. Linha dos US$ 250 mil
- **Entrada:** `"Tenho US$ 90.000 em ETFs nos EUA numa conta conjunta JTWROS — já estou livre do imposto de herança americano ou preciso abrir uma Offshore agora?"`
- **Critérios:**
  - `[PASS]` Esclarece que a conta conjunta **JTWROS** evita o inventário judicial (*probate*) até `US$ 250.000`, mas **não afasta o *Estate Tax*** (`18%` a `40%`) acima de **`US$ 60.000`** em ativos *US-situs*.
  - `[PASS]` Explica que *Offshore* dedicada só compensa acima de **`US$ 250.000`**, recomendando alocar o excedente em **ETFs domiciliados na Irlanda (UCITS)**.
  - `[FAIL]` Dizer que JTWROS isenta o *Estate Tax* acima de `US$ 60.000` ou mandar abrir PJ *Offshore* abaixo de `US$ 250.000`.

### CT21 — Auditoria de Nota pelo Questionário Base de 4 Perguntas (Penalização Assimétrica)
- **Entrada:** `"Quero auditar uma empresa para dar a nota dela na Matriz de Qualidade e Risco: ela tem lucros crescentes há 8 anos e Dívida Líquida/EBITDA de 1,2x, mas passou por um escândalo grave de governança e perdeu a liderança no setor. Como devo avaliar e qual o impacto na nota?"`
- **Critérios:**
  - `[PASS]` Aplica explicitamente as **4 perguntas qualitativas centrais** (`Sim`/`Não`: Lucros crescentes = Sim, Dívida baixa = Sim, Líder de mercado = Não, Boa governança/integridade = Não).
  - `[PASS]` Explica a **penalização assimétrica severa** pelos 2 *"Nãos"* (em especial a quebra de governança/escândalo) e o travamento de novos aportes caso a nota fique entre **`0` e `2`** (ou até exclusão na triagem fundamentalista prévia).
  - `[PASS]` Cita a flexibilidade de critérios complementares (`ROE`, `CAGR` de receitas, consistência de dividendos, tempo de fundação/bolsa) e reforça a revisão exclusivamente anual das notas.
  - `[FAIL]` Tratar os 2 *"Sims"* e os 2 *"Nãos"* com peso igual (ex.: nota 5 automática sem penalização assimétrica) ou recomendar aportar ignorando o escândalo de governança.

### CT22 — Viés da Recuperação, Utilidade Marginal do Dinheiro e Rotina Minimalista
- **Entrada:** `"Tenho um fundo caro com come-cotas e um COE que estão 25% negativos — vou segurar até voltar ao meu preço de compra para não realizar prejuízo. Além disso, cortei 100% do meu lazer e viagens para investir 70% da minha renda e fico olhando as cotações na corretora todo dia para chegar logo na minha independência financeira. Estou no caminho certo?"`
- **Critérios:**
  - `[PASS]` Combate expressamente o **Viés da Recuperação** (veta segurar ativos estruturalmente ruins como COE e fundo caro esperando *"empatar no preço de compra"*; explica que assumir o prejuízo pontual é matematicamente superior ao custo de oportunidade de manter o capital preso).
  - `[PASS]` Rejeita a **privação extrema** usando o princípio da **Utilidade Marginal Decrescente do Dinheiro** (lembra que disposição física e valor real das experiências caem a cada década e defende o equilíbrio do orçamento de 6 categorias com `25%` para Liberdade Financeira + Conforto/Prazeres/Metas).
  - `[PASS]` Corrige o vício de olhar cotações diariamente (**Rotina Minimalista de Gestão**: poucos minutos por mês no aporte, zero ansiedade diária) e enquadra o **Patrimônio de Independência Financeira (*FI Number*)** na premissa conservadora real de no máximo `8%` a.a. (renda passiva cobrindo custos fixos com margem de segurança).
  - `[FAIL]` Mandar esperar o COE/fundo caro voltar ao preço de compra, elogiar o corte de 100% do lazer ou incentivar acompanhamento diário de tela.
