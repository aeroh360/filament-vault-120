# Estado da validação

Atualizado em 02/12/2026. Este projeto é construído e testado passo a passo; a tabela diz o que foi realmente conferido.

| Etapa | Estado |
|---|---|
| Desenho técnico (4 folhas), revisão C | Pronto |
| Piso de MDF e tampas | PDFs prontos, aguardando orçamento do fornecedor |
| Adaptador do cooler (mesa 1) | **Testado:** cooler 92 mm assenta e centra na abertura, parafusos dos cantos passam livres, luva de 94 mm confere |
| Anel de borda | **Testado** entre carretéis de duas marcas, um deles de flange liso: segura e abre a ranhura de ventilação |
| Gaveta (mesa 2) | **Impressa e testada:** entra na luva com folga leve; fendas do fundo e do alto abertas. Teste da alça cheia ainda pendente |
| Duto (mesa 3) | Impresso |
| Tampa da gaveta | **Impressa e conferida** |
| Luva de vedação do cooler | **Testada em bancada** sem silicone; vedação final pendente |
| Piso impresso | STLs de teste gerados; encaixe e peso pendentes |
| Caixa do ESP e suporte do sensor | A projetar |
| Fixação do cooler com os parafusos | Pendente |
| ESPHome (PWM pelo diodo, tacômetro) | **Testado em bancada** |
| Modo de segurança (10 min → 40 %) | **Testado** |
| Fluxo do Node-RED | Implantado; falta validar com a caixa montada |
| Avisos | Criados, desativados até a montagem |
| Umidade de 20 % em operação | **Não medida.** É a meta; depende da vedação das tampas. O teste previsto é uma torre de 5 carretéis por 48 h |

## Pontos ainda abertos

- Largura real da trava de vidro do topo do aquário (define a abertura livre para tirar o carretel de cima).
- Diâmetro externo real dos carretéis: as torres a 204 mm aceitam até Ø201.
- Se a pessoa distingue a sílica laranja seca da saturada. Alternativas: pesar a gaveta (a sílica satura +10 a 20 %) ou alerta pelo sensor.
- Valor absoluto do RPM lido (a velocidade responde ao PWM de 25 kHz).
- Fonte de 12 V definitiva.
- Vedação das tampas e do passa-cabos: define se a caixa fica perto de 20 % ou em 25 a 30 %.
