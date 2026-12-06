# Projeto

## Objetivo e premissas

- Guardar o maior número possível de carretéis de 1 kg num aquário de vidro de 80 × 30 × 50 cm (externo), mantendo a umidade relativa perto de 20 %.
- Clima muito úmido: a caixa precisa ser quase estanque e a sílica precisa ser fácil de trocar e de regenerar.
- Reaproveitar material comum (cooler de 92 mm, ESP8266, sensor de umidade, fonte de 12 V) e imprimir o resto em PLA, sem peças que dependam de ferramenta de corte em casa.
- Simples: poucos tipos de peça, cada um testado antes de imprimir os grandes.

## Medidas principais

| Item | Valor |
|---|---|
| Aquário, externo | 800 × 300 × 500 mm |
| Vão interno medido | 785 × 285 mm (vidro de ~7,5 mm nas laterais, ~6 mm no fundo) |
| Piso de MDF | 783 × 283 × 6 mm, topo a 52 mm do fundo externo |
| Pés do piso | Ø24 × 40 mm, 17 unidades |
| Plenum (vão sob o piso) | 40 mm |
| Torres | 3 × 5 carretéis, centros a 204 mm de distância |
| Carretel | até Ø201 × 65 mm, deitado |
| Altura da pilha | 393 mm (5 carretéis + 4 anéis de 4 mm) |
| Zona técnica | 172 mm de largura, à esquerda |
| Duto | 186 mm de altura, 86 mm de vão interno, flange de 130 mm |
| Gaveta | 92 × 92 × 216 mm, sílica até 140 mm de altura (~0,8 kg) |

## Peças e o que cada uma faz

- **Gaveta** (`gaveta.stl`): caixa vertical de paredes de 1,6 mm. Frestas de 1,6 mm de largura nas 4 faces no alto deixam o ar entrar, e frestas de 1,6 mm no fundo deixam sair. As frestas são mais estreitas que as contas de sílica (2 a 5 mm). A alça tem dois postes a 45° que se imprimem sem suporte.
- **Tampa da gaveta** (`tampa-gaveta.stl`): flange de 120 × 120 mm com fita de EPDM, que fecha a abertura de 100 × 100 da tampa T.
- **Adaptador** (`adaptador-gaveta.stl`): base de 114 mm com abertura redonda Ø88, degrau onde a gaveta assenta e luva quadrada de 94 mm onde ela entra com folga de 1 mm. Os 4 furos dos cantos (a ±53 mm do centro, Ø4,5) ficam fora do corpo do cooler.
- **Duto** (`duto.stl`): tubo quadrado de paredes de 2 mm. Flange de baixo de 130 mm com 4 furos Ø4,2 para parafusos de madeira no MDF. Alargamento a 45° no alto até o flange de 114 mm, com 4 furos-guia Ø3,4.
- **Tampa T impressa** (`tampa-T-A.stl`, `tampa-T-B.stl`, `tala.stl`, `ponte.stl`): placa de 178 × 298 × 6 mm em duas metades unidas por meia-madeira e reforçadas por uma tala colada por baixo; uma ponte de 16,5 mm sobre as travas de vidro ampara a emenda. O resto da tampa é um vidro de 4 mm. Detalhes em [montagem.md](montagem.md#tampa).
- **Pé do piso** (`pe-piso.stl`): coluna de Ø24 com aba de Ø32, colada ao vidro com fita dupla-face.
- **Anel de borda** (`anel-borda.stl`): anel Ø200/Ø192 × 4 mm, com 6 ranhuras de 10 mm. Apoia só na borda do flange do carretel, que tem o mesmo diâmetro nas marcas testadas, e abre a folga por onde o ar sai entre os carretéis.

A pilha da zona técnica, de baixo para cima: piso de MDF, duto, cooler (25,1 mm no exemplar usado; o desenho previa 38) com a luva de vedação, adaptador, gaveta, tampa T de MDF e tampa da gaveta. Os 4 parafusos dos cantos (autoatarraxantes de cerca de 4 × 50 mm) atravessam o adaptador, passam fora do cooler e entram nos furos-guia do duto. O cooler fica prensado entre os dois e a luva fecha a volta dele; não vai espuma nas faces.

## Decisões e alternativas descartadas

Registro do que foi tentado, para quem quiser adaptar:

- **Piso impresso:** alternativa para quando não se consegue o corte do MDF (veja [montagem.md](montagem.md#piso-impresso)). Os desenhos em `desenhos/vault120_*` ainda mostram o MDF e o cooler de 38 mm.
- **Piso em acrílico:** inviável de conseguir. Trocado por PVC espumado e depois por MDF de 6 mm, que o fornecedor corta a laser. O MDF absorve umidade: todas as faces, bordas e paredes dos furos precisam ser seladas com tinta e curadas por alguns dias antes de montar.
- **Cartucho de sílica em tubos de PVC, com telas e cordas:** complicado demais para trocar. Trocado por uma gaveta única.
- **Gaveta horizontal:** não cabia na zona técnica (sobrava 11 mm até o vidro). Trocada pela gaveta vertical sobre o cooler.
- **Espaçador Ø80 entre carretéis:** apoiaria no cubo oco dos carretéis, que varia de marca. Trocado pelo anel de borda.
- **Fita dupla-face no anel de borda:** colaria no carretel. Descartada: o anel se segura pelo peso do carretel de cima.
- **Rolos em pé:** descartado, o ar sobe pelo miolo dos carretéis deitados e a troca é mais simples.

## Controle de umidade

Descrito em [eletrica.md](eletrica.md). Resumo: um sensor mede a umidade, o Home Assistant e o Node-RED aplicam histerese, e o ESP8266 ajusta o PWM do cooler. Sem comando por 10 minutos, o cooler vai a 40 %.

## Sílica

- Sílica-gel **laranja** (com indicador), cerca de 0,8 kg por gaveta, com uma segunda gaveta de reserva.
- Olhe a superfície (satura primeiro) e o fundo pela grelha (muda de cor por último).
- Para regenerar, só a sílica vai ao forno (cerca de 120 °C ou o limite da embalagem, 2 a 3 horas em camada fina). **As peças de PLA nunca vão ao forno**: amolecem perto de 55 °C.
- Mantenha a gaveta de pé: o topo é aberto.
