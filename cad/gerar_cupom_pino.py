"""Cupom de 50 x 50 mm da placa do piso, com os 4 furos de pino, para testar o encaixe do pe."""
import os
import gerar_gaveta as g
import gerar_piso_teste as p

forma = g.sq(50)
furos = g.unary_union([g.C(p.HOLE_D / 2, a, b, 12) for a in (-p.PIN_OFF, p.PIN_OFF) for b in (-p.PIN_OFF, p.PIN_OFF)])
nerv = g.unary_union([forma.difference(forma.buffer(-3.0)), g.C(20)])
cam = [(forma, 0.0, p.SKIN), (nerv, p.SKIN, p.T - p.HOLE_DEPTH), (nerv.difference(furos), p.T - p.HOLE_DEPTH, p.T)]
g.gb.gravar(g.malha(cam), os.path.join(g.STL_DIR, "cupom-pino.stl"))
print(f"cupom-pino.stl 50x50x{p.T:.0f}, solido {g.volume(cam):.1f} cm3, furo {p.HOLE_D} x {p.HOLE_DEPTH}, pino {p.PIN_D} x {p.PIN_H}")
