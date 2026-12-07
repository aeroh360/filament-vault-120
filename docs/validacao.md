# Estado da validação

Atualizado em 07/12/2026. Este projeto é construído e testado passo a passo; a tabela diz o que foi realmente conferido.

| Etapa | Estado |
|---|---|
| Adaptador do cooler (mesa 1) | **Testado:** cooler 92 mm assenta e centra na abertura, parafusos dos cantos passam livres, luva de 94 mm confere |
| Anel de borda | **Testado** entre carretéis de duas marcas, um deles de flange liso: segura e abre a ranhura de ventilação |
| Gaveta (mesa 2) | **Impressa e testada:** entra na luva com folga leve; fendas do fundo e do alto abertas. Teste da alça cheia ainda pendente |
| Duto (mesa 3) | Impresso |
| Tampa da gaveta | **Impressa e conferida** |
| Luva de vedação do cooler | **Testada em bancada** sem silicone; vedação final pendente |
| Cupom do pino do piso | **Testado:** furo de 5,4 mm e pino de 5,0 mm encaixam bem |
| Piso impresso, placa 1 | **Impressa** (PLA+, 2 paredes), com empeno menor que 1 mm |
| Piso impresso, peso | **Testado em bancada:** placa 1 sobre 5 pés, com 5 caixas de carretel de 1 kg em cima, sem mudança percebida. Deformação lenta ao longo de semanas não foi testada |
| Piso impresso, placas 2 a 8 | **Impressas e montadas** (05/12/2026), com EPDM no contorno e fita nas emendas |
| Fluxo de ar pelo piso completo | **Testado** com tirinhas de papel: a 100 % sopra bem nos 3 furos; a 50 % o último recebe um pouco menos, com fluxo perceptível. Sem anel redutor |
| Tampa T (metades A e B), tala e ponte | **Impressas e montadas** (A em PLA+ preto, B em outro PLA preto); encaixe a seco aprovado, tala colada |
| Vidro R (622 × 302 × 4 mm) | **Instalado** (07/12/2026) sobre o EPDM, com *silver tape* na junta com a T |
| Fonte de 12 V e alimentação do ESP | Definitivas em uso: fonte de 12 V para o cooler e carregador USB para o ESP |
| Caixa do ESP e suporte do sensor | A projetar |
| Fixação do cooler com os parafusos | Pendente |
| ESPHome (PWM pelo diodo, tacômetro) | **Testado em bancada** |
| Modo de segurança (10 min → 40 %) | **Testado** |
| Fluxo do Node-RED | **Validado com a caixa montada** (06/12/2026): leu 23 %, calculou o mínimo e enviou o comando; o cooler obedeceu depois de corrigido o fio do PWM |
| Fio do PWM | Estava **solto do D5** na montagem: o cooler ficou a ~4.940 RPM com o mínimo comandado e o modo de segurança não reduzia. Reconectado, o mínimo = 1.854 RPM (bancada: 1.842). O mínimo do controle passou de 0 % para 30 %, para a tela não mostrar 0 % com 1.850 RPM |
| Avisos | Criados, desativados até a umidade se mostrar estável |
| Umidade em operação | **Primeira medição (05–06/12/2026):** 500 g de sílica nova e lacrada na gaveta, sensor sob a trava do fundo. Antes de fechar a instalação a umidade ficou em 74 %; depois, 40 % em cerca de 3 minutos, 19 % em cerca de 12 e **17 % em cerca de 20 minutos**, com o cooler no mínimo. É uma medição curta: falta observar horas e dias, e o efeito da carga completa de carretéis |

## Umidade parada e troca da sílica (07/12/2026)

Com 9 carretéis na caixa, a umidade que tinha ficado em 14 a 15 % na madrugada de 06/12 subiu aos poucos e chegou a 38 %, com o cooler a 70 %. Vedar o furo dos cabos e o vidro não mudou a leitura. A sílica em uso (500 g, nova ao ser posta) continuava laranja e sem ganho de peso perceptível.

Com a troca por 497 g da reserva, por volta das 16h15, a umidade caiu para 25 % em poucos minutos e marcava 8 % às 18h47, com o cooler no mínimo.

**Conclusão:** a sílica antiga não estava mais retirando água. A causa não está explicada; pesar a sílica antiga antes e depois de regenerar deve mostrar quanta água ela tinha.

## Pontos ainda abertos

- Acompanhar a umidade por vários dias com o vidro instalado.
- Imprimir os 12 anéis de borda (4 por torre) e medir com a carga completa.
- Largura real da trava de vidro do topo do aquário (define a abertura livre para tirar o carretel de cima).
- Diâmetro externo real dos carretéis: as torres a 204 mm aceitam até Ø201.
- Critério confiável de saturação: cor e peso falharam em 07/12/2026; a umidade parada é o sinal usado por enquanto.
- Valor absoluto do RPM lido (a velocidade responde ao PWM de 25 kHz).
- Diodo ou transistor definitivo no fio de PWM.
- Vedação das tampas e do passa-cabos: define se a caixa fica perto de 20 % ou em 25 a 30 %.
