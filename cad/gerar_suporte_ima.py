"""Suporte em L do ima do sensor de abertura da tampa (Sonoff SNZB-04). Gera stl/suporte-ima-tampa.stl. Medidas em mm.

A aba cola sobre o vidro da tampa, a placa desce rente a borda e leva o ima deitado (32 x 15,6 x 13), encostado por baixo no batente.
O transmissor (47 x 27 x 13,5) cola direto na parede do aquario, deitado, logo abaixo. u = distancia da parede para fora; h = altura sobre a tampa.
Uso: python gerar_suporte_ima.py   (SOBRA = quanto o vidro passa da parede no ponto de instalacao)
"""
import os
import sys
from shapely.geometry import box
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gerar_gaveta as g  # noqa: E402

SOBRA = float(os.environ.get("SOBRA", 2.0))
IMA_L, IMA_H = 32.0, 15.6
ESP, ABA, BATENTE = 2.4, 12.0, 4.0


def suporte():
    """Perfil (u, h) extrudado na largura do ima; imprime deitado de lado, sem suporte."""
    placa = box(SOBRA, -IMA_H, SOBRA + ESP, ESP)
    aba = box(SOBRA - ABA, 0, SOBRA + ESP + BATENTE, ESP)
    return [(unary_union([placa, aba]), 0.0, IMA_L)]


if __name__ == "__main__":
    g.gb.gravar(g.malha(suporte()), os.path.join(g.STL_DIR, "suporte-ima-tampa.stl"))
    print(f"suporte-ima-tampa.stl: ~{g.volume(suporte()) * 1.24:.1f} g a 100% (sobra {SOBRA} mm)")
