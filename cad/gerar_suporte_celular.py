"""Dois pes do celular (POCO X3 sem capinha) sobre a tampa. Gera stl/pe-celular-{direito,esquerdo}.stl. Medidas em mm.

Celular deitado, inclinado 15 graus para tras, botoes para cima e cabo saindo pela direita. Cada pe: base para dupla face,
encosto (baixo no esquerdo, por causa da camera), aba frontal, batente na ponta (baixo, para nao pegar o plugue) e presilha do cabo atras. u = para a frente; h = altura.
Imprime deitado sobre o batente, sem suporte. Uso: python gerar_suporte_celular.py   (ESP_CEL = espessura medida)
"""
import math
import os
import sys
from shapely.affinity import scale
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gerar_gaveta as g  # noqa: E402

ESP_CEL = float(os.environ.get("ESP_CEL", 9.4))
VAO = ESP_CEL + 0.5
ANG = math.radians(15)
LARG, BATENTE = 30.0, 2.4
H0, BASE, ENC, ABA_ESP, ABA_ALT, ENC_ALT, BAT_ALT = 4.0, 3.0, 3.0, 2.4, 4.5, 45.0, 22.0
TRAS = -46.0
# A camera fica na ponta esquerda: o vidro comeca a 21,1 mm da borda de baixo e a 13,5 mm da ponta (paquimetro, 08/12/2026)
CAMERA_BORDA = 21.1
ENC_ALT_ESQ = CAMERA_BORDA - 3.0
CABO = 4.5


def p(frente, acima):
    """Ponto no referencial inclinado do celular -> (u, h)."""
    return (frente * math.cos(ANG) - acima * math.sin(ANG), H0 + frente * math.sin(ANG) + acima * math.cos(ANG))


def limpa(forma):
    """Fecha frestas e remove vertices quase coincidentes, que geram arestas ruins na malha."""
    return forma.buffer(0.05, join_style=2).buffer(-0.05, join_style=2).simplify(0.05)


def perfil(enc_alt):
    """enc_alt = altura do encosto; a mao-francesa se prende 11 mm abaixo do topo (no maximo a 30)."""
    pega = min(30.0, enc_alt - 6.0)
    frente = VAO + ABA_ESP
    base = box(TRAS, 0, p(frente, 0)[0], BASE)
    assento = Polygon([(p(-ENC, 0)[0], 0), p(-ENC, 0), p(0, 0), p(frente, 0), (p(frente, 0)[0], 0)])
    encosto = Polygon([p(-ENC, 0), p(0, 0), p(0, enc_alt), p(-ENC, enc_alt)])
    aba = Polygon([p(VAO, 0), p(frente, 0), p(frente, ABA_ALT), p(VAO, ABA_ALT)])
    mao = Polygon([(TRAS + 12, BASE - 0.5), (TRAS + 16, BASE - 0.5), p(-ENC + 0.5, pega), p(-ENC + 0.5, pega + 4)])
    cx, cy = TRAS + CABO / 2 + 1.6, BASE + CABO / 2
    presilha = Point(cx, cy).buffer(CABO / 2 + 1.6).difference(Point(cx, cy).buffer(CABO / 2)).difference(box(cx - 1.6, cy, cx + 1.6, cy + 10))
    presilha = presilha.difference(box(TRAS - 5, -5, TRAS + 20, 0))
    return limpa(unary_union([base, assento, encosto, aba, mao, presilha]))


def pe(espelho):
    corpo = perfil(ENC_ALT_ESQ if espelho else ENC_ALT)
    alto = ENC_ALT_ESQ if espelho else ENC_ALT
    batente = unary_union([corpo, Polygon([p(-ENC, 0), p(VAO + ABA_ESP, 0), p(VAO + ABA_ESP, ABA_ALT), p(0, min(BAT_ALT, alto)), p(-ENC, min(BAT_ALT, alto))])])
    batente = limpa(batente)
    if espelho:
        corpo, batente = (scale(x, -1, 1, origin=(0, 0)) for x in (corpo, batente))
    return [(batente, 0.0, BATENTE), (corpo, BATENTE, BATENTE + LARG)]


if __name__ == "__main__":
    for nome, espelho in (("direito", False), ("esquerdo", True)):
        g.gb.gravar(g.malha(pe(espelho)), os.path.join(g.STL_DIR, f"pe-celular-{nome}.stl"))
        print(f"pe-celular-{nome}.stl: ~{g.volume(pe(espelho)) * 1.24:.0f} g a 100%")
