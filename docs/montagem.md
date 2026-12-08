# Impressão e montagem

## Parâmetros de impressão

Usados nas peças já impressas (Bambu Lab A1, bico 0,4, PLA):

| Parâmetro | Valor |
|---|---|
| Altura da camada | 0,2 mm |
| Paredes | 4 |
| Preenchimento | 15 % giroide |
| Suportes | desligados |
| Aba (brim) | só externa, 5 mm, nas peças altas e estreitas (gaveta e duto) |
| Torre de purga | desligada (um filamento só) |

Nenhuma peça precisa de suporte. Os trechos inclinados (alça da gaveta e alargamento do duto) são a 45°. No duto, o fatiador pode avisar de "regiões flutuantes": são 4 pedacinhos de no máximo 2 mm² nos cantos, junto aos furos-guia. Dá para ignorar o aviso.

## Sequência de impressão

Imprimir uma peça pequena de cada vez e testar o encaixe antes das grandes.

| Mesa | Conteúdo | Orientação |
|---|---|---|
| 1 | `adaptador-gaveta.stl` (+ 1 `anel-borda.stl` para testar) | luva para cima |
| 2 | `gaveta.stl` sozinha | em pé, aba de 5 mm |
| 3 | `duto.stl` sozinho | em pé, aba de 5 mm |
| 4 | `tampa-gaveta.stl` | |
| 5 em diante | 1 `anel-borda.stl` por mesa (total 12) | |

Estimativas do Bambu Studio (varia com o filamento): adaptador sozinho 37 g em 1h07; gaveta 155 g em 4h51; duto 201 g em 5h02.

## Testes antes de seguir

1. **Adaptador:** o cooler de 92 mm assenta plano e centrado na abertura Ø88; os 4 parafusos dos cantos passam livres ao lado do corpo; a luva quadrada mede 94 × 94 mm por dentro.
2. **Anel de borda:** apoia na borda de pelo menos dois carretéis de marcas diferentes (incluindo um de flange liso) e segura firme com o carretel de cima por cima. Se escorregar, uma tira fina de espuma ou silicone no anel resolve. Não cole fita dupla-face no carretel.
3. **Gaveta:** entra na luva do adaptador sozinha, assenta no degrau e sai fácil pela alça. As fendas do fundo devem estar abertas, olhando contra a luz.
4. **Alça:** com a gaveta cheia (cerca de 1 kg), levante pela alça por 10 segundos. Os postes trabalham a tração (cerca de 0,4 MPa por poste na conta, contra mais de 30 MPa do PLA).

## Montagem

1. Monte o piso (veja [Piso impresso](#piso-impresso)).
2. Cole os pés ao vidro com fita dupla-face, nas posições de [`planta-fundo.png`](../desenhos/planta-fundo.png), e apoie as placas neles.
3. Prenda o duto ao piso com 4 parafusos de madeira (~3,5 × 16) pela aba de 130 mm, alinhado à janela de 80 × 80.
4. Ponha o cooler sobre o flange do duto, **sem espuma nas faces**, com a entrada de ar para cima e o lado do adesivo (saída do ar) para baixo. O cabo sai pelo entalhe da [luva de vedação](#luva-de-vedação-do-cooler). Ponha o adaptador por cima e prenda tudo com os 4 parafusos autoatarraxantes dos cantos.
5. Monte as torres: carretel, anel de borda, carretel, e assim por diante, centradas nos furos Ø60 do piso.
6. Encaixe a gaveta de sílica na luva e feche com a tampa T e a tampa da gaveta (veja [Tampa](#tampa)). Passe os cabos pelo furo de Ø20 da tampa T e vede.

## Cabo do cooler

O cooler sai da fábrica com cabo curto. Do cooler até o furo de cabos da tampa são cerca de 40 cm. Use uma extensão de ventilador de PC de **4 pinos com PWM**, macho numa ponta e fêmea na outra, de 25 a 30 cm. Não serve o extensor de LED RGB, que parece igual mas tem outra pinagem e conector fêmea nas duas pontas.

## Luva de vedação do cooler

O cooler usado mede **25,1 mm** de espessura, não os 38 mm previstos no duto. A luva (`luva-cooler.stl`, 114 × 114 × 24,6 mm) fecha a volta dele por fora dos parafusos, com um entalhe na borda de baixo para o cabo. Fica 0,5 mm mais baixa que o cooler, e um cordão de silicone preenche a diferença.

- **Testado em bancada:** o ar só escapa pelo entalhe, ainda aberto, e a saída do duto tem vento forte.
- **Pendente:** silicone nas emendas e fita autofusão no entalhe, cura de 24 h e novo teste.

## Piso impresso

8 placas de 8 mm (pele de 3 mm e nervuras), impressas com a face de cima na mesa e sem suporte, apoiadas em 17 pés com 4 pinos. O topo fica 46 mm acima do vidro do fundo, com pés de 38 mm.

| Arquivo | Conteúdo |
|---|---|
| `cupom-pino.stl` | 50 × 50 mm com 4 furos: **imprima primeiro**, com um pé, para testar o encaixe |
| `placa-1.stl` a `placa-4.stl` | fileira de um lado do aquário |
| `placa-5.stl` a `placa-8.stl` | a outra fileira (a 5 faz par com a 1, e assim por diante) |
| `pe-pino-38.stl` | pé com pinos (15) |
| `pe-pino-32.stl` | pé mais baixo, para apoiar sobre um remendo de 6 mm no fundo (2) |

As posições dos pés estão em [`desenhos/planta-fundo.png`](../desenhos/planta-fundo.png) e vêm da lista `PES` de `cad/gerar_piso_teste.py`. Os remendos e travas desenhados são os do aquário deste projeto: ajuste `cad/gerar_planta_fundo.py` ao seu.

**Ordem sugerida:** cupom, placa 1 e os 5 pés dela, teste de peso, e só então o resto. Ao tirar cada peça da mesa, escreva o número por baixo e uma seta indicando a mesma parede em todas. O conjunto usa cerca de 0,9 kg de PLA. Com 2 paredes, as placas 1 e 5 dão 105 g e 3 h cada.

**Montagem (feita em 05/12/2026):**

1. Quadro de EPDM de 3 mm entre o piso e o duto: 130 × 130 por fora, abertura de 90 × 90, com os 4 furos a 120 mm entre si.
2. Fita *silver tape* sobre a emenda das placas 1 e 5, sem cobrir os furos-guia, e nas demais emendas.
3. 4 parafusos de madeira (~3,5 × 16), 2 em cada placa, apertando só até o EPDM ficar com cerca de 2 mm.
4. Tira de EPDM adesivo (3 × 10 mm, uma face com cola) em todo o contorno do piso, entre as placas e o vidro, para fechar as frestas laterais (cerca de 3 mm de cada lado e 2,5 mm em cada ponta, com o vão interno de 788 × 288 mm medido). Centralize o piso.

**Teste do ar, com o piso completo e sem tampa:** tirinhas de papel sobre os 3 furos. A 100 % o ar sopra bem nos 3. A 50 % o último furo recebe um pouco menos, mas com fluxo bem perceptível; por isso não foi preciso anel redutor nos furos.

**Estado:** as 8 placas estão impressas e montadas. Veja [validacao.md](validacao.md).

## Tampa

A tampa tem duas partes. **T** é impressa e fica perto do duto: leva a abertura da gaveta (100 × 100) e o furo de cabos. **R** é um vidro liso de 4 mm que cobre o resto. Ambas apoiam na **borda do aquário** sobre a fita de EPDM; a ponte impressa só ampara a emenda por baixo.

| Peça | Arquivo | Medidas |
|---|---|---|
| Metade A (frente) | `tampa-T-A.stl` | 178 × 154 × 6 mm |
| Metade B (fundo) | `tampa-T-B.stl` | 178 × 154 × 6 mm, modelada **virada** para imprimir sem suporte |
| Tala | `tala.stl` | 30 × 20 × 3 mm |
| Ponte | `ponte.stl` | 250 × 16,5 × 12 mm, imprime deitada |
| Vidro R | `desenhos/vidro_tampa_vidracaria.pdf` | 622 × 302 × 4 mm, bordas lapidadas, até 1 mm menor |

As duas metades se unem por uma **emenda a meia-madeira** de 10 mm no meio (y = 149 mm). Desenhos: [`previa-tampas.png`](../desenhos/previa-tampas.png), [`montagem-tampa.png`](../desenhos/montagem-tampa.png) e [`tala-posicao.png`](../desenhos/tala-posicao.png).

Medidas do aquário usadas (externo 800 × 300 mm, vidro de 5,9 mm): do topo do piso até a borda, 453 mm; da borda até o topo das travas de vidro, 15 mm; as travas começam a 33 mm do vidro da ponta; do vidro da ponta ao centro do duto, 90 mm. Confira as suas antes de gerar.

### Montagem da tampa T

1. **Encaixe a seco.** A metade A com a face que tocou a mesa para **baixo**; a B por cima, com a face que tocou a mesa para **cima**. O degrau da B deita sobre o da A e as bordas ficam no mesmo nível.
2. **Prenda a emenda por cima** com *silver tape*, vire a tampa e cole a **tala** atravessada na emenda, na faixa entre o furo de cabos e a abertura, com cola de cianoacrilato (pouca, em gotas). Por baixo a emenda não fica no meio da tala: 15 mm ficam de um lado e 5 mm do outro, como no desenho.
3. **Ponte.** Ponha a ponte atravessada nas duas travas de vidro, a uns 15 cm da ponta do duto, sob a emenda. Ela tem 16,5 mm de altura e as travas ficam a 15 mm da borda, então a tampa ainda assenta na borda; uma ponte mais alta levantaria a tampa e abriria a vedação.
4. **EPDM** (3 × 10 mm, adesivo) em toda a volta da borda de vidro, **sem esticar**, com as pontas encostadas nos cantos. Limpe o vidro com álcool antes.
5. Apoie a tampa T e depois o vidro R, encostado nela, e vede a junta com *silver tape*. O vidro passa cerca de 1 mm das bordas do aquário. Para abrir o vidro é preciso descolar a fita; a troca da sílica é pela T e não mexe nele.

### Pontos de vazamento a vedar

Borda de EPDM, emenda A–B, junta T–R, furo de cabos e tampa da gaveta (com EPDM por baixo do flange).

### Furo de cabos (Ø20)

Sem prensa-cabo: passe os cabos, enrole a tira de EPDM em volta deles (cola para dentro, também entre os cabos) até formar uma rolha de 21 a 22 mm, empurre no furo girando e cubra com *silver tape*. Silicone também serve; deixe curar antes de fechar.

Se preferir um **prensa-cabo**: o que foi medido tem rosca de 20,3 mm e porca de 26,7 mm. Na posição atual do furo a porca bate no EPDM da borda, na tala e no flange da tampa da gaveta. Seria preciso mover o furo para a faixa do fundo (cerca de 4 cm da ponta, em torno de y = 235 mm, Ø20,5) e reimprimir só a metade B.

### Sensor de umidade

Colado com a fita VHB do próprio sensor **sob a trava do fundo**, a uns 25 cm da ponta do duto, com as fendas para baixo. Perto da entrada da gaveta o sensor leria otimista, porque ali o ar acabou de passar pela sílica. O corpo do sensor não passa pelo furo de Ø20: passe só o conector até o lado de fora (cabo de 45 cm é suficiente).

### Sensor de abertura da tampa (opcional)

Sonoff SNZB-04 na lateral, com as duas peças deitadas: o ímã em cima, no suporte `suporte-ima-tampa.stl` (sobe com a tampa), e o transmissor logo abaixo, na parede.

1. Cole a aba do suporte sobre o vidro com dupla face (~1 mm), com a placa encostada na borda, e o ímã na placa, encostado por baixo no batente.
2. Cole o transmissor direto na parede, com o topo cerca de 13 mm abaixo da face inferior da tampa, centrado no ímã e com as marcas voltadas para ele.
3. Confira a leitura de aberto e fechado antes de fixar em definitivo.

O suporte é para o vidro passando **2 mm** da parede no ponto de instalação; para outra sobra, gere com `SOBRA=<mm> python cad/gerar_suporte_ima.py`. PLA, 0,20 mm, 3 paredes, deitado de lado, sem suporte.

### Mostrador no celular (opcional)

Dois pés colados com dupla face na tampa seguram um POCO X3 sem capinha, deitado e inclinado 15° para trás: `pe-celular-direito.stl` e `pe-celular-esquerdo.stl`. Botões para cima, cabo saindo pela direita e preso nas presilhas de trás. Cole com o celular já encaixado nos dois pés. Como a tampa abre girando pela borda de trás, deixe pelo menos 10 cm livres atrás.

PLA ou PETG, 3 paredes, 15 a 20 % de preenchimento, deitado sobre o batente, sem suporte. Para outra espessura de aparelho: `ESP_CEL=<mm> python cad/gerar_suporte_celular.py`. O esquerdo tem o encosto mais baixo (18 mm) para não bater na câmera, que fica nessa ponta. O pé direito foi impresso e testado em 08/12/2026.
