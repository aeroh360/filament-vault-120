# Pedido do MDF

As peças de MDF são cortadas sob medida por um fornecedor local. Os PDFs prontos ficam em `desenhos/`:

| PDF | Peça | Quantidade |
|---|---|---|
| [`chapa_mdf_fornecedor.pdf`](../desenhos/chapa_mdf_fornecedor.pdf) | Piso 783 × 283 mm, 3 furos Ø60, janela 80 × 80, 4 chanfros de 12 mm | 1 |
| [`tampas_mdf_fornecedor.pdf`](../desenhos/tampas_mdf_fornecedor.pdf) | Tampa T 178 × 298 mm e tampa R 619 × 298 mm | 1 de cada |

## Pontos de atenção

- **Material:** MDF de 6 mm, de preferência branco (melamina nas duas faces). Aceita-se de 6 a 9 mm, desde que a espessura real seja informada. Uso interno em ambiente seco: não precisa ser MDF resistente à umidade, porque tudo é selado com tinta depois.
- **Tolerância do piso:** a medida externa tem +1 / −0 mm. A peça pode vir até 1 mm maior (o ajuste é na lixa), nunca menor.
- **Corte a laser:** serve para MDF. As bordas queimadas são aceitáveis, porque são seladas com tinta. Para **PVC não use laser**: libera gás corrosivo e tóxico.
- **Tampas:** a tampa T tem uma abertura de 100 × 100 mm (canto inferior esquerdo em 40,5; 99) e um furo Ø20 (centro em 155; 225). A tampa R é lisa. As posições são medidas a partir do canto inferior esquerdo de cada peça, vista de cima, com a frente do aquário embaixo.
- **Medida do aquário:** os PDFs usam um vão interno de 785 × 285 mm. Meça o seu e ajuste os parâmetros em `cad/desenho_vault120.py` antes de pedir.

Para regenerar os PDFs depois de mudar um parâmetro, veja o README.
