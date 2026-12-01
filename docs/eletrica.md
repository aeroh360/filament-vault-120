# Elétrica e controle

## Ligações

O cooler é um ventilador de 4 fios com controle por PWM (Delta AUB0912VH, 12 V, 0,6 A). Identifique cada pino pela **posição no conector**, não pela cor: o pino 1 fica ao lado do chanfro (o recorte) da carcaça.

| Pino do conector | Função | Vai para |
|---|---|---|
| 1 | GND | GND da fonte de 12 V e GND do ESP (comum) |
| 2 | +12 V | +12 V da fonte |
| 3 | Tacômetro | entrada D6 do NodeMCU, com pull-up de 10 kΩ para 3,3 V |
| 4 | Controle PWM | saída D5 do NodeMCU |

Alimentação: fonte de 12 V com pelo menos 1 A livre para o cooler. O ESP é alimentado por um carregador USB de 5 V (ou conversor de 12 V para 5 V). O GND do ESP e o da fonte precisam ser o mesmo.

**Antes de ligar o tacômetro ao ESP**, meça a tensão nesse pino com o cooler ligado só na fonte. Perto de 0 V quer dizer saída em coletor aberto e o pull-up de 10 kΩ resolve. Acima de 3,3 V há um pull-up interno e é preciso um divisor de tensão para não queimar o ESP.

Confirme a ordem dos pinos do seu cooler antes de energizar. Alguns fabricantes seguem a mesma ordem do padrão de PC; o conector tem chanfro, então ele só encaixa de um jeito.

## Controle

1. Um sensor de umidade e temperatura (Si7021 num Sonoff TH16, integrado ao Home Assistant) mede a umidade da caixa.
2. O Node-RED aplica histerese: liga quando a umidade passa de 25 %, desliga abaixo de 18 %, com o cooler variando de 30 a 100 %.
3. O ESPHome no ESP8266 recebe o comando e ajusta o PWM em D5. Lê o tacômetro em D6 com `pulse_counter`.
4. Sem comando do Home Assistant por 10 minutos, o cooler vai a 40 % (failsafe).
5. Alertas, por exemplo no Telegram: tacômetro em zero com o cooler ligado, ou umidade acima do alvo com o cooler a 100 % por 30 minutos (sílica saturada).

Os fluxos do Node-RED e a configuração do ESPHome ainda não foram escritos: é a etapa 6 do roteiro. O PWM de 25 kHz no ESP8266 precisa ser confirmado (`esp8266_pwm`); se ficar instável, teste uma frequência menor e ouça o ruído. Teste também se o cooler gira ou para com PWM em 0 %.

## Esquema

O esquema de ligação está na folha 3 do desenho técnico: [`desenhos/vault120_folha3.png`](../desenhos/vault120_folha3.png).
