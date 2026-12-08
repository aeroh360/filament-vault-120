# Filament Vault 120

Secador e armário de filamento para impressora 3D feito dentro de um aquário de vidro de **80 × 30 × 50 cm**. Guarda **15 carretéis** deitados, em 3 torres de 5, com umidade relativa de cerca de 20 % mesmo em clima muito úmido. Usa sílica-gel laranja numa gaveta de troca rápida, um cooler de 92 mm e peças impressas em PLA.

> English summary: [README.en.md](README.en.md)

**Estado do projeto: montado e em operação.** Piso impresso (8 placas), tampa T impressa, tampa de vidro e eletrônica estão instalados. Em 07/12/2026 a umidade subiu até 38 % e ficou parada; com a troca da sílica caiu para 25 % em minutos e chegou a **8 %** no mesmo dia, com o cooler no mínimo. Ainda falta observar o regime ao longo de dias. Detalhes em [docs/validacao.md](docs/validacao.md).

## Como funciona

O ar circula em circuito fechado:

1. O ar úmido da caixa entra pelas frestas no alto de uma **gaveta vertical** cheia de sílica laranja.
2. Atravessa a sílica de cima para baixo e sai pela grelha do fundo da gaveta.
3. Um cooler de 92 mm empurra o ar para baixo, por um **duto quadrado**, até uma janela de 80 × 80 mm no **piso impresso**.
4. Sob o piso há um vão (plenum) de 40 mm. Dele o ar sobe por 3 furos de Ø60, um sob cada torre, pelo miolo dos carretéis.
5. O ar sai pelas folgas entre os carretéis e volta, pelo espaço livre do alto, até a gaveta.

A troca da sílica não exige abrir o aquário: levanta-se a tampa pequena, tira-se a gaveta pela alça e põe-se a reserva. Leva cerca de 1 minuto.

![Planta do fundo: pés e placas do piso](desenhos/planta-fundo.png)

## O que tem no repositório

| Pasta | Conteúdo |
|---|---|
| [`stl/`](stl) | Peças impressas: gaveta, tampa, adaptador, duto, luva do cooler, anel de borda, piso e pés |
| [`desenhos/`](desenhos) | Planta do fundo, montagem da tampa e o PDF do vidro |
| [`cad/`](cad) | Scripts em Python que geram os STLs e os desenhos a partir dos mesmos parâmetros |
| [`esphome/`](esphome) e [`node-red/`](node-red) | Firmware do ESP8266 e gerador do fluxo de controle |
| [`docs/`](docs) | Projeto, montagem, elétrica e estado da validação |

## Lista de peças

**Impressas em PLA** (impressora com mesa de 256 mm, como a Bambu Lab A1):

| Peça | Arquivo | Qtd |
|---|---|---|
| Gaveta de sílica | `gaveta.stl` | 1 (+1 reserva) |
| Tampa da gaveta | `tampa-gaveta.stl` | 1 |
| Adaptador do cooler | `adaptador-gaveta.stl` | 1 |
| Duto de 186 mm | `duto.stl` | 1 |
| Luva de vedação do cooler | `luva-cooler.stl` | 1 |
| Anel de borda Ø200 × 4 | `anel-borda.stl` | 12 |
| Suporte do ímã do sensor de abertura (opcional) | `suporte-ima-tampa.stl` | 1 |
| Pés do celular na tampa (opcional) | `pe-celular-direito.stl`, `pe-celular-esquerdo.stl` | 1 de cada |

**Tampa:** `tampa-T-A.stl` e `tampa-T-B.stl` (metades que se unem por meia-madeira), `tala.stl` e `ponte.stl`. O resto é um vidro liso de 622 × 302 × 4 mm, pedido à vidraçaria (PDF em `desenhos/`). Veja [montagem.md](docs/montagem.md#tampa).

**Piso:** `placa-1.stl` a `placa-8.stl`, 15 × `pe-pino-38.stl` e 2 × `pe-pino-32.stl`. Veja [montagem.md](docs/montagem.md#piso-impresso).


**Eletrônica e outros:** cooler de 4 fios PWM de 92 mm (12 V, 0,6 A), microcontrolador ESP8266 ou ESP32, sensor de umidade (Si7021 ou equivalente), fonte de 12 V, sílica-gel laranja (cerca de 500 g em uso; a gaveta comporta perto de 0,8 kg), fita de espuma EPDM, silicone, um diodo de sinal (1N4148) e 8 parafusos. As medidas estão em [docs/projeto.md](docs/projeto.md).

## Gerar os arquivos

Requer Python 3 com `numpy`, `shapely` (2.1 ou mais novo) e `matplotlib`.

```powershell
cd cad
python gerar_gaveta.py               # STLs da gaveta, adaptador, duto, luva e anel
python gerar_piso_teste.py --stl     # placas do piso e pés
python gerar_planta_fundo.py         # planta do fundo
python gerar_tampas_vidro.py --stl   # tampa T impressa, tala, ponte e PDF do vidro
python gerar_montagem_tampa.py       # desenho de montagem da tampa
python gerar_desenho_tala.py         # posição da tala
```

A variável `PLATE_TOP` é a altura do topo do piso a partir do fundo externo do aquário (padrão 52 mm); a altura do duto se ajusta sozinha.

## Adaptando para outro aquário

As medidas estão nos parâmetros do topo dos scripts em `cad/`. Os carretéis de marcas diferentes variam de diâmetro e de largura: meça os seus antes de fixar o espaçamento entre as torres.

## Licença

[CC BY-NC-SA 4.0](LICENSE): pode copiar, adaptar e redistribuir, com crédito, sem uso comercial e mantendo a mesma licença. Vale para os desenhos, os STLs, a documentação e os scripts.
