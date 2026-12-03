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
| 4 | `tampa-gaveta.stl` + 8 `pe-piso.stl` | |
| 5 | 9 `pe-piso.stl` + 1 `anel-borda.stl` | |
| 6 a 15 | 1 `anel-borda.stl` por mesa (total 12) | |

Estimativas do Bambu Studio (varia com o filamento): adaptador sozinho 37 g em 1h07; gaveta 155 g em 4h51; duto 201 g em 5h02.

## Testes antes de seguir

1. **Adaptador:** o cooler de 92 mm assenta plano e centrado na abertura Ø88; os 4 parafusos dos cantos passam livres ao lado do corpo; a luva quadrada mede 94 × 94 mm por dentro.
2. **Anel de borda:** apoia na borda de pelo menos dois carretéis de marcas diferentes (incluindo um de flange liso) e segura firme com o carretel de cima por cima. Se escorregar, uma tira fina de espuma ou silicone no anel resolve. Não cole fita dupla-face no carretel.
3. **Gaveta:** entra na luva do adaptador sozinha, assenta no degrau e sai fácil pela alça. As fendas do fundo devem estar abertas, olhando contra a luz.
4. **Alça:** com a gaveta cheia (cerca de 1 kg), levante pela alça por 10 segundos. Os postes trabalham a tração (cerca de 0,4 MPa por poste na conta, contra mais de 30 MPa do PLA).

## Montagem

1. Sele o MDF (piso e tampas) com tinta em todas as faces, bordas e furos e deixe curar.
2. Cole os pés ao vidro com fita dupla-face, nas posições da folha 4 do desenho, e apoie o piso neles.
3. Prenda o duto ao piso com 4 parafusos de madeira (~3,5 × 16) pela aba de 130 mm, alinhado à janela de 80 × 80.
4. Ponha o cooler sobre o flange do duto, **sem espuma nas faces**, com a entrada de ar para cima e o lado do adesivo (saída do ar) para baixo. O cabo sai pelo entalhe da [luva de vedação](#luva-de-vedação-do-cooler). Ponha o adaptador por cima e prenda tudo com os 4 parafusos autoatarraxantes dos cantos.
5. Monte as torres: carretel, anel de borda, carretel, e assim por diante, centradas nos furos Ø60 do piso.
6. Encaixe a gaveta de sílica na luva e feche com a tampa T e a tampa da gaveta. Passe os cabos pelo passa-cabos Ø20 da tampa T.

## Cabo do cooler

O cooler sai da fábrica com cabo curto. Do cooler até o furo de cabos da tampa são cerca de 40 cm. Use uma extensão de ventilador de PC de **4 pinos com PWM**, macho numa ponta e fêmea na outra, de 25 a 30 cm. Não serve o extensor de LED RGB, que parece igual mas tem outra pinagem e conector fêmea nas duas pontas.

## Luva de vedação do cooler

O cooler usado mede **25,1 mm** de espessura, não os 38 mm previstos no duto. A luva (`luva-cooler.stl`, 114 × 114 × 24,6 mm) fecha a volta dele por fora dos parafusos, com um entalhe na borda de baixo para o cabo. Fica 0,5 mm mais baixa que o cooler, e um cordão de silicone preenche a diferença.

- **Testado em bancada:** o ar só escapa pelo entalhe, ainda aberto, e a saída do duto tem vento forte.
- **Pendente:** silicone nas emendas e fita autofusão no entalhe, cura de 24 h e novo teste.

## Piso impresso (em teste)

Alternativa ao piso de MDF, para quem não consegue o corte: 8 placas de 8 mm (pele de 3 mm e nervuras), impressas com a face de cima na mesa e sem suporte, apoiadas em pés com 4 pinos. O topo continua 46 mm acima do vidro, com pés de 38 mm.

| Arquivo | Conteúdo |
|---|---|
| `cupom-pino.stl` | 50 × 50 mm com 4 furos: **imprima primeiro**, com um pé, para testar o encaixe |
| `placa-1.stl`, `placa-2.stl` | as 2 primeiras das 8 placas |
| `pe-pino-38.stl` | pé com pinos |
| `pe-pino-32.stl` | pé mais baixo, para apoiar sobre um remendo de 6 mm no fundo |

As posições dos pés estão em [`desenhos/planta-fundo.png`](../desenhos/planta-fundo.png). Os remendos e travas desenhados são os do aquário deste projeto: ajuste `cad/gerar_planta_fundo.py` ao seu. Vede as emendas e a borda com fita de alumínio.

**Estado:** encaixe do pino, teste de peso (cerca de 5 kg por 1 a 2 dias) e as outras 6 placas ainda não foram feitos. A placa 1 fatiada deu 105 g e 3 h.
