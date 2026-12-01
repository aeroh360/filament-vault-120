"""Geração de malha STL a partir de polígonos 2D (shapely) extrudados por camadas.

Cada peça do projeto é uma lista de (polígono, z0, z1). `prisma` extruda um polígono
entre z0 e z1, `validar` confere se a casca é fechada (cada aresta aparece uma vez em
cada sentido) e `gravar` escreve o STL binário. Só depende de numpy e shapely.
"""
import numpy as np
from shapely import constrained_delaunay_triangles
from shapely.geometry.polygon import orient


def poligonos(g):
    """Lista os polígonos de uma geometria (Polygon, MultiPolygon ou coleção)."""
    if g.is_empty:
        return []
    if g.geom_type == "Polygon":
        return [g]
    return [p for p in g.geoms if p.geom_type == "Polygon" and not p.is_empty]


def prisma(g, z0, z1):
    """Triangulação de um prisma reto: tampa de cima, de baixo e paredes."""
    tris = []
    for poly in poligonos(g):
        poly = orient(poly, 1.0)
        for t in constrained_delaunay_triangles(poly).geoms:
            a, b, c = [np.array(p) for p in t.exterior.coords[:3]]
            if (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) < 0:
                b, c = c, b
            tris.append([(*a, z1), (*b, z1), (*c, z1)])
            tris.append([(*a, z0), (*c, z0), (*b, z0)])
        for ring in [poly.exterior, *poly.interiors]:
            co = list(ring.coords)
            for p, q in zip(co[:-1], co[1:]):
                tris.append([(*p, z0), (*q, z0), (*q, z1)])
                tris.append([(*p, z0), (*q, z1), (*p, z1)])
    return np.array(tris, dtype=np.float64)


def validar(tris):
    """Retorna (número de arestas ruins, volume em mm³). Casca válida: 0 arestas ruins, volume > 0."""
    r = np.round(tris, 5)
    d = {}
    for t in r:
        for k in range(3):
            e = (tuple(t[k]), tuple(t[(k + 1) % 3]))
            d[e] = d.get(e, 0) + 1
    ruins = [e for e, c in d.items() if c != 1 or d.get((e[1], e[0]), 0) != 1]
    vol = np.einsum("ij,ij->i", tris[:, 0], np.cross(tris[:, 1], tris[:, 2])).sum() / 6.0
    return len(ruins), vol


def gravar(tris, caminho):
    """Escreve um STL binário."""
    dt = np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")])
    n = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
    arr = np.zeros(len(tris), dtype=dt)
    arr["n"] = n
    arr["v"] = tris.reshape(-1, 9)
    with open(caminho, "wb") as f:
        f.write(b"Filament Vault 120".ljust(80, b" "))
        f.write(np.uint32(len(tris)).tobytes())
        arr.tofile(f)
