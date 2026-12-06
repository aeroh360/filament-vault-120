# Elétrica e controle

Testado em bancada e na primeira operação com o cofre montado (05–06/12/2026).

## Alimentação

Duas fontes separadas: uma de **12 V** para o cooler e um **carregador de celular** na USB do NodeMCU. O GND das duas precisa ser comum.

## Ligações

Cooler de 4 fios PWM de 92 mm (Delta AUB0912VH, 12 V, 0,6 A). Identifique cada pino pela **posição no conector**, não pela cor: o pino 1 fica ao lado do chanfro da carcaça.

| Pino | Função | Vai para |
|---|---|---|
| 1 | GND | GND da fonte de 12 V **e** GND do NodeMCU |
| 2 | +12 V | +12 V da fonte (nunca no NodeMCU) |
| 3 | Tacômetro | D6, direto (usa o pull-up interno do ESP8266) |
| 4 | PWM | D5, **através de um diodo ou transistor** |

```mermaid
flowchart LR
  F[Fonte 12 V] -->|+12 V| C[Cooler 4 fios]
  F ---|GND comum| C
  F ---|GND comum| E[NodeMCU]
  U[Carregador USB] -->|5 V| E
  C -->|pino 3, tacômetro| E
  E -->|D5, pelo diodo| C
```

### Não ligue o pino 4 direto no D5

No cooler testado o pino 4 fica em **4,02 V** (o pino 3, em 0,03 V), acima dos 3,3 V do ESP8266. Meça o seu antes de ligar.

- **Diodo de sinal** (1N4148 ou equivalente): pino 4 no lado sem faixa, D5 no lado **com faixa**. Foi o que se testou, com um diodo reaproveitado de uma placa velha. O ESPHome não precisa inverter o sinal.
- **Transistor NPN** (alternativa, não testada): D5 → 1 kΩ → base; coletor no pino 4; emissor no GND. Aqui o sinal fica invertido (`inverted: true` no pino).

Antes de ligar o tacômetro, confira que o pino 3 não passa de 3,3 V.

## Medições em bancada

| PWM | RPM lido |
|---|---|
| 100 % | 5526 |
| 60 % | 3216 |
| 30 % | 1848 |
| 0 % | 1842 |

- O cooler **não para em 0 %**: há um piso de cerca de 1850 RPM, o mesmo de 30 %. A faixa útil é de 30 a 100 %, e por isso o controle "Cooler velocidade" do firmware tem **mínimo de 30 %**: a tela nunca mostra um valor que não existe (0 % com 1.850 RPM parecia contraditório). Para desligar de verdade seria preciso cortar os 12 V.
- A proporção acompanha o PWM, mas o **valor absoluto não foi verificado** (anúncios dão 3800 RPM para a família; a versão pode ser outra).

## Controle

1. Um sensor de umidade (Si7021 num Sonoff TH16, no Home Assistant) mede a caixa. O relé do TH16 não é usado.
2. O Node-RED aplica histerese: começa a secar acima de 25 % e volta ao mínimo abaixo de 18 %. Secando: 40 % até 25 % de umidade, 50 % até 30 %, 70 % até 40 % e 100 % acima disso.
3. O fluxo reenvia o comando a cada 5 minutos.
4. **Modo de segurança** (testado): 10 minutos sem comando, o ESP leva o cooler a 40 %.
5. Avisos (cooler parado ou offline; umidade acima de 40 % por 30 minutos) nascem **desativados**: ligue depois que a umidade se mostrar estável.
6. O estado "secando" fica só na memória do Node-RED. Depois de um reinício ou de um deploy, se a umidade estiver entre 18 e 25 %, o fluxo assume "não está secando" e comanda 30 % (rotação mínima). Se passar de 25 %, volta a subir sozinho.

## Diagnóstico: o cooler não obedece

Sintoma visto na montagem (quando o mínimo ainda era 0 %): com o mínimo comandado o cooler seguiu a **~4.940 RPM**, e o modo de segurança (40 % depois de 10 min sem comando) também não reduziu nada. Um cooler de 4 fios corre a toda velocidade quando o pino 4 (PWM) não recebe sinal.

1. No Home Assistant, ponha "Cooler velocidade" em 50 % e espere 20 s. O RPM deve cair para cerca de 3.000.
2. Se não cair, confira o fio do diodo entre o **D5** e o pino 4 do cooler: conector solto ou diodo invertido (faixa do lado do D5).
3. Neste projeto o fio estava desconectado do D5. Reconectado, o mínimo deu 1.854 RPM, igual ao da bancada.

## Arquivos

- [`esphome/vault-120.yaml`](../esphome/vault-120.yaml): firmware.
- [`node-red/gerar_fluxo_cofre.py`](../node-red/gerar_fluxo_cofre.py): gera `fluxo-cofre.json` para importar. Depois de importar, escolha o servidor do Home Assistant, ajuste os nomes das entidades e troque o nó `debug` dos avisos pelo seu nó de notificação.

## Gravação do ESP8266

Se a porta do chip CH340 não abrir no computador, grave com a placa no USB da máquina do Home Assistant (ESPHome → instalar pelo computador que executa o ESPHome). Depois, as atualizações vão por Wi-Fi.
