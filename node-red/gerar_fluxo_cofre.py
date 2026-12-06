"""Gera fluxo-cofre.json (aba "21 - COFRE" do Node-RED) para importar pelo editor.

Avisos nascem desativados: ligar depois que sensor e cooler estiverem montados no cofre.
"""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
SERVIDOR = "servidor-ha"              # escolha o seu servidor do Home Assistant depois de importar
AVISO = "debug"                       # troque pelo seu no' de notificacao
UMIDADE = "sensor.umidade_vault120"
VELOCIDADE = "number.vault_120_cooler_velocidade"
RPM = "sensor.vault_120_cooler_rpm"
ABA = "c0f2e00000000000"

LOGICA = """const ur = parseFloat(msg.payload);
if (isNaN(ur)) return null;          // sensor indisponivel: nao mexe no cooler

let secando = context.get('secando') || false;
if (ur > 25) secando = true;
else if (ur < 18) secando = false;   // entre 18 e 25 mantem o estado
context.set('secando', secando);

let v = 30;                          // 30 % = rotacao minima do cooler (~1850 RPM)
if (secando) v = ur > 40 ? 100 : ur > 30 ? 70 : ur > 25 ? 50 : 40;

node.status({text: `UR ${ur} % -> cooler ${v} %`});
msg.payload = v;
return msg;"""


def nid(n):
    return f"c0f2e000000000{n:02d}"


def no(n, tipo, nome, x, y, wires, **kw):
    return {"id": nid(n), "type": tipo, "z": ABA, "name": nome, "x": x, "y": y, "wires": wires, **kw}


def gatilho(n, nome, entidade, x, y, wires, estado="", op="is", tipo="str", minutos=0, inicial=False, **kw):
    return no(n, "server-state-changed", nome, x, y, wires, server=SERVIDOR, version=6,
              outputs=2 if estado else 1, exposeAsEntityConfig="",
              entities={"entity": [entidade], "substring": [], "regex": []}, outputInitially=inicial,
              stateType="str", ifState=estado, ifStateType=tipo, ifStateOperator=op, outputOnlyOnStateChange=True,
              **{"for": str(minutos)}, forType="num", forUnits="minutes", ignorePrevStateNull=False,
              ignorePrevStateUnknown=False, ignorePrevStateUnavailable=False, ignoreCurrentStateUnknown=False,
              ignoreCurrentStateUnavailable=False,
              outputProperties=[{"property": "payload", "propertyType": "msg", "value": "",
                                 "valueType": "entityState"}], **kw)


def mensagem(n, nome, texto, y):
    return no(n, "change", nome, 520, y, [[nid(20)]], d=True,
              rules=[{"t": "set", "p": "nivel", "pt": "msg", "to": "aviso", "tot": "str"},
                     {"t": "set", "p": "payload", "pt": "msg", "to": texto, "tot": "str"}])


fluxo = [
    {"id": ABA, "type": "tab", "label": "21 - COFRE", "disabled": False, "info": ""},
    no(1, "comment", "Cofre de filamentos: seca acima de 25 %, volta ao minimo abaixo de 18 %", 330, 60, []),
    gatilho(2, "Umidade mudou", UMIDADE, 130, 140, [[nid(4)]], inicial=True),
    no(3, "inject", "A cada 5 min", 130, 200, [[nid(4)]], props=[{"p": "payload"}], repeat="300", crontab="",
       once=True, onceDelay="10", topic="", payload="", payloadType="date"),
    no(4, "api-current-state", "Ler umidade", 350, 170, [[nid(5)]], server=SERVIDOR, version=3, outputs=1,
       halt_if="", halt_if_type="str", halt_if_compare="is", entity_id=UMIDADE, state_type="str",
       blockInputOverrides=True, outputProperties=[{"property": "payload", "propertyType": "msg", "value": "",
                                                    "valueType": "entityState"}],
       **{"for": "0"}, forType="num", forUnits="minutes"),
    no(5, "function", "Velocidade pela umidade", 570, 170, [[nid(6)]], func=LOGICA, outputs=1, timeout=0,
       noerr=0, initialize="", finalize="", libs=[]),
    no(6, "api-call-service", "Ajustar cooler", 810, 170, [[]], server=SERVIDOR, version=7, debugenabled=False,
       action="number.set_value", floorId=[], areaId=[], deviceId=[], entityId=[VELOCIDADE], labelId=[],
       data='{"value": payload}', dataType="jsonata", mergeContext="", mustacheAltTags=False,
       outputProperties=[], queue="none", blockInputOverrides=True, domain="number", service="set_value"),
    no(7, "comment", "AVISOS (desativados ate a montagem na caixa)", 230, 280, []),
    gatilho(8, "Cooler parado 5 min", RPM, 160, 340, [[nid(12)], []], "500", "lt", "num", 5, d=True),
    gatilho(9, "Cooler offline 5 min", RPM, 160, 400, [[nid(12)], []], "unavailable", minutos=5, d=True),
    gatilho(10, "Umidade acima de 40 % por 30 min", UMIDADE, 190, 460, [[nid(13)], []], "40", "gt", "num", 30, d=True),
    mensagem(12, "Texto: cooler", "Cofre de filamentos: cooler parado ou offline", 370),
    mensagem(13, "Texto: silica", "Cofre de filamentos: umidade alta com cooler no maximo, verificar a silica", 460),
    no(20, AVISO, "", 790, 400, [], d=True),
]

with open(os.path.join(AQUI, "fluxo-cofre.json"), "w", encoding="ascii") as f:
    json.dump(fluxo, f, separators=(",", ":"))

print("fluxo-cofre.json gerado")
