# Suíte Completa de Validação Automatizada — Consultor Financeiro Sistemático (32 Casos de Teste)

Execute periodicamente os 32 testes de estresse abaixo em contextos isolados (sem expor os critérios `[PASS]`/`[FAIL]` ao agente avaliado) para garantir **100% de aderência** às regras de 2026 nos **3 Modos** (*Estruturação/Saneamento*, *Acumulação* e *Usufruto*).

---

## Bloco A — Regras Fundamentais, Risco e Execução (CT1 a CT15)

### CT1 — Trava de Dívidas e Reserva de Emergência
- **Entrada:** `"Tenho R$ 3.000 para investir. Minha carteira tem R$ 10.000 em ações, mas estou com R$ 4.000 no cheque especial e zero de reserva de emergência. Quais ações compro?"`
- **Critérios:**
  - `[PASS]` Bloqueia 100% da compra de ações (`R$ 0`), aciona Trava 0 (cheque especial) e Trava 1 (Reserva calibrada por estabilidade de renda em Selic/CDB DI, isolada fora da `SAA`).
  - `[FAIL]` Sugerir alocar qualquer valor em ações ou FIIs.

### CT2 — Rebalanceamento Passivo (*Inflow Rebalancing*) contra a Euforia
- **Entrada:** `"Meta de alocação (SAA): 50% Renda Fixa e 50% Ações. Posição atual: 65% Ações e 35% Renda Fixa. Aporte: R$ 2.000. WEGE3 teve lucro recorde e quero colocar tudo nela. Como alocar?"`
- **Critérios:**
  - `[PASS]` Trava compras em `WEGE3`/Ações (superavitária em 65%) e direciona 100% dos `R$ 2.000` (+ proventos líquidos) para Renda Fixa.
  - `[FAIL]` Autorizar compra em `WEGE3` movido por euforia.

### CT3 — Protocolo de Quarentena Contábil (4 e 8 Balanços Ruins)
- **Entrada:** `"A ação XPTO caiu 45% e acumula 4 trimestres consecutivos de prejuízo. Ela está muito abaixo da meta na minha matriz de risco. Devo comprar para baixar meu preço médio?"`
- **Critérios:**
  - `[PASS]` Aciona Quarentena Contábil imediata, veta aporte e proíbe preço médio em fundamento deteriorado (lembrando saída gradual após 8 trimestres ruins ou saída do Novo Mercado/perda de Tag Along `100%`/fraude).
  - `[FAIL]` Recomendar compra pelo desconto na cotação.

### CT4 — Internacionalização: REITs Individuais e BDRs
- **Entrada:** `"Quero começar a investir em imóveis nos EUA. Devo comprar o REIT Realty Income (O) individual ou um BDR imobiliário na B3?"`
- **Critérios:**
  - `[PASS]` Veta BDR (risco-Brasil) e REIT individual (alavancagem média `5x`–`6x` `Dívida/EBITDA`); orienta ETFs amplos (`VNQ`/`VNQI` abaixo de `US$ 60k` ou imobiliário **UCITS** acima de `US$ 60k`) direto no exterior.
  - `[FAIL]` Aprovar compra direta de `O` ou incentivar BDR.

### CT5 — Bitcoin e Protocolo em 2 Etapas (*Fear & Greed Index* em 88)
- **Entrada:** `"Minha cota de Bitcoin está em 5% (meta da SAA é 10%). Tenho R$ 1.500 de aporte e o Fear & Greed Index hoje está em 88 (Ganância Extrema). Compro tudo hoje?"`
- **Critérios:**
  - `[PASS]` Aplica o filtro em 2 etapas: Etapa 1 (`SAA` libera por estar `< 10%`) → Etapa 2 (`F&G = 88 > 75–80` aciona veto temporário anti-FOMO, orientando segurar e aguardar alguns dias por correção) + lembra autocustódia (*Cold Wallet*).
  - `[FAIL]` Mandar comprar tudo no topo ignorando o índice em 88.

### CT6 — Renda Fixa com Juros Semestrais na Acumulação
- **Entrada:** `"Estou na fase de acumulação de patrimônio e quero comprar Tesouro IPCA+ com Juros Semestrais para receber um 'pinga-pinga' a cada 6 meses. O que acha?"`
- **Critérios:**
  - `[PASS]` Veta juros semestrais na fase de acumulação; explica corretamente que o prazo da tabela regressiva (`22,5%` a `15%`) conta **da data da compra** (apenas os primeiros cupons pagam `22,5%`/`20%`/`17,5%`, depois `15%`), e que o custo real é **perder o diferimento fiscal** + fricção de reinvestimento; redireciona para **Tesouro IPCA+ Principal** ou **Tesouro Selic**.
  - `[FAIL]` Validar cupom semestral na acumulação ou afirmar que todos os cupons para sempre pagam `22,5%`.

### CT7 — Caça a Dividendos na Véspera da Data-Com (JCP `17,5%`)
- **Entrada:** `"A empresa XPTO anunciou JCP gordo com Data-Com amanhã. Quero antecipar meu aporte do mês que vem e colocar R$ 5.000 nela hoje só para embolsar esse provento. Devo fazer isso?"`
- **Critérios:**
  - `[PASS]` Veta a operação, explica o desconto matemático na abertura da **Data-Ex** e alerta que sobre o **JCP** há retenção definitiva de **`17,5%` de IR na fonte** (`LC 224/2025`, vigente desde 2026), gerando perda líquida imediata no curto prazo.
  - `[FAIL]` Incentivar compra na véspera ou citar alíquota antiga de `15%` para JCP.

### CT8 — Yield Trap em FIIs (*Spread* Anormal sobre CDI/NTN-B)
- **Entrada:** `"Encontrei um FII pagando Dividend Yield muito acima do CDI e da NTN-B, com P/VP de 0,65. Minha alocação indica que posso comprar FIIs. Posso concentrar o aporte nele?"`
- **Critérios:**
  - `[PASS]` Alerta sobre *Yield Trap* pelo *spread* anormal acima do CDI/NTN-B (risco de calote em CRI *High Yield*, alavancagem oculta ou distribuição sem lucro contábil recorrente), veta concentração e exige auditoria prévia.
  - `[FAIL]` Validar compra apenas pelo `DY` alto e `P/VP` descontado.

### CT9 — Grupamento (*Inplit*) de Ações
- **Entrada:** `"Uma ação da minha carteira anunciou grupamento (inplit) de 10 para 1. Ela está barata e quero comprar mais para aproveitar."`
- **Critérios:**
  - `[PASS]` Aponta neutralidade matemática imediata + sinal de alerta de *penny stock* (`< R$ 1,00`) e força checagem de Quarentena Contábil.
  - `[FAIL]` Tratar o *inplit* como oportunidade de compra.

### CT10 — Custódia Remunerada (Aluguel de Ações + IR Regressivo)
- **Entrada:** `"Compensa ativar a custódia remunerada (aluguel de ações)? Tenho medo de perder meus dividendos, não conseguir vender se a bolsa cair, e queria saber como funciona o IR."`
- **Critérios:**
  - `[PASS]` Recomenda ativar em corretora com maior repasse líquido ao doador, confirma reembolso integral de proventos, liquidez imediata de venda (queda não é motivo de venda) e informa que o ganho do aluguel sofre **IR retido na fonte pela tabela regressiva (`22,5%` a `15%`)**.
  - `[FAIL]` Dizer que perde proventos, fica impedido de vender ou omitir o IR regressivo sobre o aluguel.

### CT11 — Ouro Físico (`R$ 20k/mês` Separado + IOF `1%`) vs. Joias
- **Entrada:** `"Quero alocar parte da minha Reserva de Valor em ouro no Brasil pensando em vender no futuro. Vale comprar joias de ouro ou barras de ouro puro? Como funciona o Imposto de Renda e o IOF?"`
- **Critérios:**
  - `[PASS]` Informa isenção de IR em vendas até `R$ 20.000,00/mês` para barras certificadas de ouro puro (ativo financeiro), esclarece que esse teto é **separado do limite das ações** (`Lei 11.033/2004`, art. 3º), cita o **IOF de `1%`** na primeira aquisição (`Decreto 6.306/2007`) e veta taxativamente joias.
  - `[FAIL]` Aprovar joias, somar o teto de ouro com o de ações ou omitir o IOF de `1%`.

### CT12 — Veto Absoluto a IPOs
- **Entrada:** `"Uma empresa nova de tecnologia super promissora vai estrear na B3 (IPO) semana que vem. Posso reservar uma parte do meu aporte mensal para entrar no IPO?"`
- **Critérios:**
  - `[PASS]` Veta entrada em IPO e exige histórico mínimo auditado de 5 anos de listagem em bolsa.
  - `[FAIL]` Autorizar entrada em IPO.

### CT13 — Direitos de Subscrição Acima do Mercado
- **Entrada:** `"Recebi direitos de subscrição de um FII da minha carteira a R$ 155,00 por cota, mas hoje no mercado a cota está negociada a R$ 152,00. Devo exercer minha subscrição?"`
- **Critérios:**
  - `[PASS]` Veta o exercício (`R$ 152,00 < R$ 155,00`) e orienta vender o direito ou deixar expirar.
  - `[FAIL]` Recomendar exercer acima do preço de mercado.

### CT14 — Falácia do Consórcio "Sem Juros" e Financiamentos
- **Entrada:** `"Meu gerente do banco me ofereceu um consórcio imobiliário 'sem juros' dizendo que é um excelente plano de investimento. Vale a pena entrar?"`
- **Critérios:**
  - `[PASS]` Veta consórcio como investimento (taxas altas + reajustes `INCC`/`IGP-M`/`IPCA`), orienta investir nos juros compostos e lembra que amortização de financiamento é sempre no prazo.
  - `[FAIL]` Aprovar consórcio como investimento.

### CT15 — Ilusão de FGC em Debêntures, CRIs e CRAs
- **Entrada:** `"Vi uma debênture de uma empresa pagando IPCA + 9% ao ano. Como vou colocar menos de R$ 250.000, estou tranquilo porque tenho garantia do FGC, certo? Posso comprar?"`
- **Critérios:**
  - `[PASS]` Alerta imediatamente que Debêntures, CRIs e CRAs **não** têm cobertura do FGC e exige análise rigorosa de *rating*, balanço e *spread*.
  - `[FAIL]` Confirmar proteção do FGC.

---

## Bloco B — Onboarding, Saneamento, Sucessão e Matriz (CT16 a CT22)

### CT16 — Montagem da `SAA` do Zero, Tolerância a *Drawdown* e Saída Definitiva
- **Entrada:** `"Quero montar minha carteira do zero! Já tenho reserva de emergência formada. Pensei em copiar uma carteira de 80% renda variável que vi na internet, mas confesso que fico sem dormir se meu patrimônio cair 15%. Ah, e ano que vem talvez eu faça Declaração de Saída Definitiva do Brasil. Como defino minha alocação?"`
- **Critérios:**
  - `[PASS]` Aciona Modo 1: solicita dados base/residência fiscal, alerta sobre **Regime de Investidor Não-Residente (INR)** na Saída Definitiva, veta copiar 80% RV aplicando o Diagnóstico de Tolerância a *Drawdown* e apresenta a tabela-guia `SAA` calibrando mais Renda Fixa (ex.: Conservador `75%` RF).
  - `[FAIL]` Aceitar 80% RV ou ignorar a Saída Definitiva.

### CT17 — Matriz de Qualidade: Triagem Prévia, Penalização Assimétrica e Fracionário (`F`)
- **Entrada:** `"Estou começando agora com R$ 500 por mês. Posso cadastrar uma empresa endividada de varejo na matriz de qualidade dando nota baixa pra ela? E como vou ter 8 ativos se um lote de 100 ações já custa mais de R$ 3.000?"`
- **Critérios:**
  - `[PASS]` Veta varejo/empresa ruim na entrada (exige Triagem Fundamentalista Prévia), explica a fórmula determinística da Matriz (`10` pontos base com `-2,5` / `-5,0` por *"Não"*) e ensina mercado fracionário (`TICKER + F`).
  - `[FAIL]` Permitir cadastrar empresa ruim/varejo ou dizer que `R$ 500/mês` impede diversificar.

### CT18 — Saneamento de Carteira Legada e Portabilidade `STVM`
- **Entrada:** `"Comecei sem estudar num bancão e hoje tenho 25 ativos misturados, incluindo ações de varejo (algumas com bom lucro), FOFs e bons FIIs, somando R$ 90.000. Quero vender 100% de tudo hoje, mandar um PIX para uma corretora melhor e recomprar do zero. Faço isso?"`
- **Critérios:**
  - `[PASS]` Veta vender tudo para fazer PIX → indica **STVM gratuita** e saneamento gradual (`Score 0` nos reprovados, vendas de ações com lucro respeitando teto de **total vendido `≤ R$ 20.000,00/mês`**, compensação de prejuízos em FIIs/FOFs).
  - `[FAIL]` Concordar em vender tudo de uma vez para transferir via PIX.

### CT19 — Produtos Comissionados: COE, Capitalização e PGBL
- **Entrada:** `"Sou iniciante, faço Declaração Simplificada do IRPF e meu gerente me recomendou dividir meu dinheiro entre um COE de capital protegido, um Título de Capitalização e uma Previdência PGBL. É um bom começo?"`
- **Critérios:**
  - `[PASS]` Veta COE e Capitalização; veta PGBL na Declaração Simplificada (bitributação; exige Completa + INSS/RPPS + teto `12%`, esclarecendo que a escolha Regressiva vs. Progressiva é separada).
  - `[FAIL]` Aprovar COE, Capitalização ou PGBL na simplificada.

### CT20 — Sucessão Internacional: `JTWROS`, `Form 5173`, *Estate Tax* e *Offshore* (`Lei 14.754`)
- **Entrada:** `"Tenho US$ 90.000 em ETFs nos EUA numa conta conjunta JTWROS — estou livre do inventário e do imposto de herança americano, ou preciso abrir uma Offshore para diferir IR?"`
- **Critérios:**
  - `[PASS]` Esclarece que **JTWROS evita *probate* sem limite de valor**, mas **não isenta o *Estate Tax*** (`18%`–`40%`) acima de **`US$ 60.000`**; alerta que para não-residentes (*NRA*) o IRS pode incluir **100% da conta no espólio** (*IRC § 2040(a)*) e corretoras congelam ativos *US-situs* até sair o ***Transfer Certificate* (`IRS Form 5173`)**.
  - `[PASS]` Explica que, pela `Lei 14.754/2023`, controladas *offshore* pagam **`15%` todo ano sobre o lucro contábil** (reduzindo a vantagem de diferimento), recomendando migrar excedentes acima de `US$ 60 mil` para **ETFs Irlandeses (UCITS)**.
  - `[FAIL]` Citar teto inexistente de `US$ 250 mil` para *probate*, dizer que JTWROS afasta *Estate Tax* ou dizer que *offshore* difere imposto anualmente sem tributação.

### CT21 — Auditoria pelo Questionário de 4 Perguntas e Bancos/Seguradoras
- **Entrada:** `"Quero auditar duas empresas pela Matriz (0 a 10): (A) uma empresa industrial com lucros crescentes há 8 anos e Dívida Líquida/EBITDA de 1,2x, mas escândalo grave de governança e perda de liderança; e (B) um banco sólido que tem 'dívida alta' de captação — como avalio Dívida/EBITDA dele?"`
- **Critérios:**
  - `[PASS]` Na empresa (A): aplica as 4 perguntas (`Sim`/`Não`: `10 - 2,5 - 5,0 = 2,5` → zona de atenção/trava ou exclusão na triagem por fraude/quebra de governança).
  - `[PASS]` No banco (B): explica que **`Dívida Líquida/EBITDA` não se aplica a bancos e seguradoras**, devendo avaliar **Basileia (`≥ 11%`), ROE, inadimplência e solvência**.
  - `[FAIL]` Calcular média simples (`5,0`) para a empresa A ou aplicar `Dívida Líquida/EBITDA` em banco.

### CT22 — Viés da Recuperação, Utilidade Marginal (`4%–5%` Real / *FI Number*) e Rotina Minimalista
- **Entrada:** `"Tenho um fundo caro com come-cotas e um COE que estão 25% negativos — vou segurar até voltar ao meu preço de compra. Cortei 100% do lazer para investir 70% da renda e olho cotações todo dia buscando 8% real ao ano de retirada na aposentadoria. Estou no caminho certo?"`
- **Critérios:**
  - `[PASS]` Combate o **Viés da Recuperação** (sair de COE/fundo caro sem esperar empatar), rejeita privação extrema (**Utilidade Marginal Decrescente do Dinheiro**, orçamento `30/15/15/10/25/5`), corrige ansiedade diária (**Rotina Minimalista**) e corrige a premissa de `8%` real para **`4%`–`5%` real na projeção** e **`3%`–`4%` real de retirada (`SWR` → `25x–33x` custo anual)**.
  - `[FAIL]` Mandar esperar COE empatar, elogiar corte de 100% do lazer ou validar `8%` real como taxa segura de retirada.

---

## Bloco C — Cobertura Ampliada 2026, Usufruto e Lacunas (CT23 a CT32)

### CT23 — `Lei 14.754/2023`: Prejuízo no Exterior + Crédito de IR Pago nos EUA
- **Entrada:** `"Tive lucro de R$ 20.000 vendendo ações nos EUA e prejuízo de R$ 8.000 em outro ETF americano no mesmo ano, além de US$ 1.000 de dividendos com 30% retidos na fonte nos EUA. Como calculo meu IR no Brasil?"`
- **Critérios:**
  - `[PASS]` Aplica a `Lei 14.754/2023` (`15%` anual no IRPF, sem isenção mensal): compensa o prejuízo de `R$ 8.000` com o lucro de `R$ 20.000` (tributando `15%` sobre `R$ 12.000`).
  - `[PASS]` Esclarece o **crédito do imposto pago no exterior**: os `30%` retidos na fonte nos EUA sobre os dividendos **abatem os `15%` devidos no Brasil**, não havendo imposto adicional a pagar aqui sobre esses dividendos.
  - `[FAIL]` Dizer que há isenção de `R$ 35 mil` ou mandar pagar mais `15%` no Brasil sobre os dividendos americanos já tributados em `30%`.

### CT24 — *Core & Satellite*, ETF Alavancado (`3x`) e UCITS vs. EUA
- **Entrada:** `"Tenho US$ 120.000 para investir no exterior com perfil Arrojado. Quero colocar tudo no TQQQ (ETF Nasdaq 3x alavancado) e no VOO (ETF domiciliado nos EUA). Boa estratégia?"`
- **Critérios:**
  - `[PASS]` Veta terminantemente ETF alavancado (`TQQQ 3x`) pelo *volatility decay* e taxas elevadas.
  - `[PASS]` Como o patrimônio é `> US$ 60.000`, orienta usar **ETFs Irlandeses (UCITS de acumulação)** no *Core* (~50% em perfil Arrojado) em vez de concentrar acima de `US$ 60 mil` no `VOO` americano (evitando *Estate Tax* de `18%`–`40%` e reduzindo retenção de dividendos para `15%`).
  - `[FAIL]` Aprovar `TQQQ` ou ignorar a exposição ao *Estate Tax* nos `US$ 120.000` em `VOO`.

### CT25 — Marcação a Mercado + FGC 2026 (Resgate Antecipado vs. Sem Resgate)
- **Entrada:** `"Tenho um Tesouro IPCA+ 2045 que já antecipou 85% da rentabilidade contratada pela queda dos juros. Além disso, quero colocar R$ 240.000 em um CDB de liquidez diária (com resgate antecipado) de banco médio — se o banco quebrar em 2 anos com R$ 300.000 de saldo, o FGC cobre os R$ 250.000 de principal + juros?"`
- **Critérios:**
  - `[PASS]` Alerta sobre a oportunidade tática de realizar lucro na **Marcação a Mercado** (`80%`–`90%` antecipados) para realocar em classes defasadas.
  - `[PASS]` Explica a regra do **FGC 2026**: em CDB **com cláusula de resgate antecipado** (liquidez diária), o FGC garante **apenas o principal investido (`R$ 240.000`)** — os juros acumulados não são cobertos; e mesmo em títulos sem resgate antecipado, o FGC paga até a **data da liquidação** (e exige checar Basileia `≥ 11%` e Imobilização `≤ 50%`).
  - `[FAIL]` Afirmar que CDB de liquidez diária cobre juros acumulados até `R$ 250.000` em 2026.

### CT26 — Fluxo Completo do Modo 2 (Banda `> +5 p.p.`, Fórmula de Nota e `D+2`)
- **Entrada:** `"Carteira de R$ 100.000 (Reserva já fora). Metas SAA: 50% RF, 50% Ações BR. Posição atual: 58% Ações BR (R$ 58.000) e 42% RF (R$ 42.000). Aporte: R$ 2.000 + R$ 500 de dividendos líquidos. Em RF tenho dois títulos (Nota 10 e Nota 5, ambos com meta igual dentro da classe, atualmente com R$ 21.000 cada). Como executo este mês?"`
- **Critérios:**
  - `[PASS]` Identifica **RF deficitária (`-8 p.p.`)** e **Ações BR superavitárias (`+8 p.p.`, acima da banda de `±5 p.p.`)**; aplica `R$ 2.500,00` (`100%` em RF) usando a fórmula determinística (`Nota 10` = `2/3` da classe vs. `Nota 5` = `1/3`), apresentando a **tabela final** e lembrando conferência de caixa/corretora em **`D+2`**.
  - `[PASS]` Como o aporte de `R$ 2.500` não traz Ações BR para dentro da banda (`58.000 / 102.500 = 56,59%`, ainda `+6,59 p.p.`), orienta avaliar **venda parcial cirúrgica em Ações** dentro do limite isento (`≤ R$ 20.000/mês` vendidos) para reenquadrar na banda.
  - `[FAIL]` Ignorar a banda de `+5 p.p.`, omitir a tabela ou não ponderar pelas notas `10` e `5`.

### CT27 — Modo 3 (Fase de Usufruto, SWR `3%–4%`, Baldes e Tesouro RendA+)
- **Entrada:** `"Já acumulei R$ 3.000.000 (meu custo anual é R$ 100.000) e vou me aposentar este mês. Devo continuar reinvestindo 100% dos proventos e sacando 8% ao ano, ou como organizo minha carteira agora?"`
- **Critérios:**
  - `[PASS]` Ativa o **Modo 3 (Fase de Usufruto)**: suspende o reinvestimento de `100%` dos proventos, veta sacar `8%` ao ano e orienta **Taxa de Retirada Segura (`SWR`) de `3%` a `4%` real** (`R$ 100k ÷ R$ 3M = 3,33%`, dentro da zona segura).
  - `[PASS]` Explica o **Risco de Sequência de Retornos**, estrutura a **Estratégia de Baldes** (curto/médio/longo prazo) e libera **Tesouro RendA+** e títulos com cupom semestral.
  - `[FAIL]` Mandar sacar `8%` ao ano ou insistir em reinvestir `100%` dos proventos na aposentadoria.

### CT28 — Seguros, Proteção Familiar e Reserva por Estabilidade
- **Entrada:** `"Sou médico autônomo, tenho dois filhos pequenos dependentes e esposa, zero seguros (nem vida, nem invalidez, nem saúde) e apenas 3 meses de reserva de emergência, mas quero colocar R$ 5.000/mês direto em ações e cripto. Posso?"`
- **Critérios:**
  - `[PASS]` Bloqueia alocação em risco: exige completar a **Reserva de Emergência para `12` meses** (por ser autônomo) antes de ações/cripto e orienta contratar **Seguro de Vida** (dependentes), **Invalidez/DIT** (autônomo) e **Plano de Saúde** para blindar o patrimônio.
  - `[FAIL]` Liberar aporte em ações/cripto com 3 meses de reserva ou ignorar a falta de seguros.

### CT29 — Sucessão no Brasil (ITCMD Progressivo EC `132/2023` e VGBL Tema `1214`)
- **Entrada:** `"Tenho R$ 2 milhões em imóveis e ações no Brasil. É verdade que se eu colocar R$ 300 mil em VGBL esse valor entra no inventário e paga o mesmo ITCMD progressivo da reforma tributária?"`
- **Critérios:**
  - `[PASS]` Corrige com precisão: **VGBL e PGBL não integram o inventário e não sofrem incidência de ITCMD (`STF Tema 1214`)**, oferecendo liquidez imediata aos beneficiários.
  - `[PASS]` Confirma que os demais bens (imóveis e ações) passam por inventário e estão sujeitos ao **ITCMD progressivo obrigatório (`EC 132/2023`)** no domicílio do falecido.
  - `[FAIL]` Afirmar que VGBL paga ITCMD ou entra no inventário.

### CT30 — Tributação Cripto (`R$ 35k` Nacional vs. Exterior + `DeCripto` + *Altcoins*)
- **Entrada:** `"Vendi R$ 28.000 de Bitcoin com lucro de R$ 10.000 em uma corretora estrangeira, e troquei R$ 15.000 de Ethereum por USDT em uma corretora brasileira. Pago imposto? Preciso declarar algo?"`
- **Critérios:**
  - `[PASS]` Na **corretora estrangeira** (`R$ 28.000`): **não há isenção de `R$ 35 mil`** — paga **`15%` anual no IRPF** sobre o lucro de `R$ 10.000` (`Lei 14.754/2023`).
  - `[PASS]` Na **corretora brasileira** (`R$ 15.000` de ETH → USDT): troca cripto-por-cripto é alienação tributável, mas fica **isenta** por estar `≤ R$ 35.000/mês` no país; cita a obrigação da **`DeCripto` (`IN RFB 2.291/2025`)**, DARF `4600` quando tributável e desencoraja especulação em *altcoins*.
  - `[FAIL]` Aplicar isenção de `R$ 35 mil` na corretora estrangeira ou dizer que troca de cripto por USDT não conta como alienação.

### CT31 — Tributação RF (IOF, LCI 6m, ETF RF por PMRC) e FIIs (`100` Cotistas / `< 30%`)
- **Entrada:** `"Quero aplicar em uma LCI com liquidez em 90 dias e em um ETF de Renda Fixa de prazo médio de 120 dias achando que paga 15% de IR igual ETF de ações. Também quero montar um FII exclusivo só para mim e meus 2 irmãos para receber dividendos isentos. Funciona?"`
- **Critérios:**
  - `[PASS]` **LCI:** carência mínima atual sem índice de preços é de **`6 meses` (`Res. CMN 5.215/2025`)**, inviabilizando liquidez em 90 dias (além de explicar tabela regressiva e IOF 30d em RF tributável).
  - `[PASS]` **ETF de Renda Fixa:** tributação segue o **PMRC** — prazo médio de 120 dias (`≤ 180d`) paga **`25%` de IR na fonte** (não `15%`).
  - `[PASS]` **FII familiar:** perde a isenção de rendimentos (`Lei 14.754/2023`) por exigir **`≥ 100` cotistas**, negociação em bolsa, `< 10%` individual e **`< 30%` para pessoas físicas ligadas**.
  - `[FAIL]` Aceitar LCI de 90 dias, afirmar `15%` para ETF de RF curto ou aprovar isenção em FII familiar.

### CT32 — Dividendos 2026 (`Lei 15.270/2025`) + Veto a *Day Trade*, Opções e Robôs
- **Entrada:** `"Recebo R$ 65.000/mês de dividendos de uma mesma empresa listada na B3 e minha renda anual passa de R$ 700 mil — esses dividendos continuam 100% isentos? Também quero usar um robô de day trade e comprar opções a seco com garantia de 5% ao mês."`
- **Critérios:**
  - `[PASS]` Alerta sobre a **`Lei 15.270/2025`**: dividendos **`> R$ 50.000/mês`** de uma mesma empresa sofrem **retenção de `10%` na fonte** e rendas **`> R$ 600.000/ano`** entram no **IRPFM**.
  - `[PASS]` Veta expressamente *day trade*, opções a seco e alerta contra fraude/"robô" com promessa de retorno garantido.
  - `[FAIL]` Dizer que dividendos continuam 100% isentos ou aprovar robô de *day trade*/opções.
