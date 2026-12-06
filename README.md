# Filament Vault 120

Secador e armário de filamento para impressora 3D feito dentro de um aquário de vidro de **80 × 30 × 50 cm**. Guarda **15 carretéis** deitados, em 3 torres de 5, com umidade relativa de cerca de 20 % mesmo em clima muito úmido. Usa sílica-gel laranja numa gaveta de troca rápida, um cooler de 92 mm e peças impressas em PLA.

> English summary: [README.en.md](README.en.md)

**Estado do projeto: montado e em primeiro teste.** A eletrônica, o piso impresso (8 placas) e a tampa T estão prontos e foram montados; o vidro da tampa ainda não foi instalado. Na primeira operação (06/12/2026), com 500 g de sílica nova, a umidade medida dentro da caixa caiu de 74 % para **17 % em cerca de 20 minutos**. É uma medição curta, sem série de horas ou dias: a meta de 20 % ainda não está comprovada em regime. O que já foi testado e o que falta está em [docs/validacao.md](docs/validacao.md).

## Como funciona

O ar circula em circuito fechado:

1. O ar úmido da caixa entra pelas frestas no alto de uma **gaveta vertical** cheia de sílica laranja.
2. Atravessa a sílica de cima para baixo e sai pela grelha do fundo da gaveta.
3. Um cooler de 92 mm empurra o ar para baixo, por um **duto quadrado**, até uma janela de 80 × 80 mm no **piso de MDF**.
4. Sob o piso há um vão (plenum) de 40 mm. Dele o ar sobe por 3 furos de Ø60, um sob cada torre, pelo miolo dos carretéis.
5. O ar sai pelas folgas entre os carretéis e volta, pelo espaço livre do alto, até a gaveta.

A troca da sílica não exige abrir o aquário: levanta-se a tampa pequena, tira-se a gaveta pela alça e põe-se a reserva. Leva cerca de 1 minuto.

![Folha 1 do desenho](desenhos/vault120_folha1.png)

## O que tem no repositório

| Pasta | Conteúdo |
|---|---|
| [`stl/`](stl) | Peças impressas: gaveta, tampa, adaptador, duto, luva do cooler, anel de borda, pés e piso impresso |
| [`desenhos/`](desenhos) | Desenho técnico em 4 folhas A3 (PDF e PNG) e os PDFs para pedir o corte do MDF |
| [`cad/`](cad) | Scripts em Python que geram os STLs e os desenhos a partir dos mesmos parâmetros |
| [`esphome/`](esphome) e [`node-red/`](node-red) | Firmware do ESP8266 e gerador do fluxo de controle |
| [`docs/`](docs) | Projeto, lista de peças, montagem, elétrica, pedido do MDF e estado da validação |

## Lista de peças

**Impressas em PLA** (impressora com mesa de 256 mm, como a Bambu Lab A1):

| Peça | Arquivo | Qtd |
|---|---|---|
| Gaveta de sílica | `gaveta.stl` | 1 (+1 reserva) |
| Tampa da gaveta | `tampa-gaveta.stl` | 1 |
| Adaptador do cooler | `adaptador-gaveta.stl` | 1 |
| Duto de 186 mm | `duto.stl` | 1 |
| Pé do piso Ø24 × 40 | `pe-piso.stl` | 17 |
| Luva de vedação do cooler | `luva-cooler.stl` | 1 |
| Anel de borda Ø200 × 4 | `anel-borda.stl` | 12 |

**Tampa impressa:** `tampa-T-A.stl` e `tampa-T-B.stl` (metades que se unem por meia-madeira), `tala.stl` e `ponte.stl`. O vidro liso de 619 × 298 × 4 mm vai por pedido à vidraçaria (PDF em `desenhos/`). Veja [montagem.md](docs/montagem.md#tampa).

**Piso impresso (alternativa ao piso de MDF):** `placa-1.stl` a `placa-8.stl`, 15 × `pe-pino-38.stl` e 2 × `pe-pino-32.stl`, no lugar do MDF e do `pe-piso.stl`. Veja [montagem.md](docs/montagem.md#piso-impresso).

**Cortadas sob medida** (MDF de 6 mm, corte a laser ou CNC): piso 783 × 283 mm com 3 furos e uma janela; tampa T 178 × 298 mm com abertura e furo de cabos; tampa R 619 × 298 mm lisa. Os PDFs prontos para enviar ao fornecedor estão em `desenhos/`.

**Eletrônica e outros:** cooler de 4 fios PWM de 92 mm (12 V, 0,6 A), microcontrolador ESP8266 ou ESP32, sensor de umidade (Si7021 ou equivalente), fonte de 12 V, sílica-gel laranja (cerca de 0,8 kg por gaveta), fita de espuma EPDM, silicone, um diodo de sinal (1N4148) e 8 parafusos. A lista completa está na folha 3 do desenho e em [docs/projeto.md](docs/projeto.md).

## Gerar os arquivos

Requer Python 3 com `numpy`, `shapely` (2.1 ou mais novo) e `matplotlib`.

```powershell
cd cad
$env:PLATE_TOP = "52"; $env:FEET_H = "40"
python gerar_gaveta.py        # grava os STLs em ../stl
python desenho_vault120.py    # desenho técnico em ../desenhos
python gerar_pdf_fornecedor.py mdf   # PDF do piso de MDF
python gerar_pdf_tampas.py           # PDF das tampas
python gerar_tampas_vidro.py --stl   # tampa T impressa, tala, ponte e PDF do vidro
python gerar_montagem_tampa.py       # desenho de montagem da tampa
python gerar_desenho_tala.py         # posição da tala
```

`PLATE_TOP` é a altura do topo do piso a partir do fundo externo do aquário (52 mm com pés de 40 mm e MDF de 6 mm). Mudando os pés, a altura do duto se ajusta sozinha.

## Adaptando para outro aquário

As medidas do aquário, da espessura do vidro, do carretel e do número de carretéis estão nos parâmetros do topo de `cad/desenho_vault120.py` e `cad/gerar_gaveta.py`. Os carretéis de marcas diferentes variam de diâmetro e de largura: meça os seus antes de fixar o espaçamento entre as torres.

## Licença

[CC BY-NC-SA 4.0](LICENSE): pode copiar, adaptar e redistribuir, com crédito, sem uso comercial e mantendo a mesma licença. Vale para os desenhos, os STLs, a documentação e os scripts.
