# Filament Vault 120

A 3D-printer filament dry box built inside an **80 × 30 × 50 cm glass aquarium**. It stores **15 spools** lying flat, in 3 towers of 5, at a design target of about 20 % relative humidity, even in a very humid climate. It uses orange silica gel in a quick-swap drawer, one 92 mm fan and PLA-printed parts.

> Documentation is in Brazilian Portuguese ([README.md](README.md) and [docs/](docs)). This page is a summary.

**Status: assembled, first test running.** Electronics and control were bench-tested. Do not wire the fan PWM pin straight to the ESP8266 (it sat at 4.02 V): use a signal diode, see [docs/eletrica.md](docs/eletrica.md). The printed floor (alternative to MDF, 8 plates) and the printed lid section are built; the glass part of the lid is not installed yet. In the first run (2026-12-06), with 500 g of new silica, the humidity inside the box dropped from 74 % to **17 % in about 20 minutes**. This is a short measurement, not a steady-state result: 20 % RH over days is still unproven. See [docs/validacao.md](docs/validacao.md) for what was tested and what is still open. If the fan ignores the commanded speed, check the PWM wire to D5 first (see the diagnostics section in [docs/eletrica.md](docs/eletrica.md)).

## How it works

Air flows in a closed loop:

1. Humid air from the box enters through slits at the top of a **vertical drawer** filled with orange silica.
2. It crosses the silica from top to bottom and leaves through a printed grille at the bottom of the drawer.
3. A 92 mm fan pushes it down through a **square duct** to an 80 × 80 mm window in the **MDF floor plate**.
4. Under the plate there is a 40 mm plenum. From there the air rises through three Ø60 holes, one under each tower, through the spool bores.
5. It leaves through the gaps between spools and returns through the free space at the top to the drawer.

Swapping the silica does not require opening the aquarium: lift the small lid, pull the drawer by its handle and drop in the spare. It takes about a minute.

## Contents

| Folder | What is inside |
|---|---|
| [`stl/`](stl) | Printed parts: drawer, drawer lid, fan adapter, duct, fan sleeve, rim ring, floor foot and the optional printed floor |
| [`desenhos/`](desenhos) | 4-sheet A3 technical drawing (PDF and PNG) and the PDFs used to order the MDF cuts |
| [`cad/`](cad) | Python scripts that generate the STLs and drawings from one set of parameters |
| [`esphome/`](esphome), [`node-red/`](node-red) | ESP8266 firmware and control flow generator |
| [`docs/`](docs) | Design notes, assembly, electronics, MDF order and validation status (Portuguese) |

## Parts

Printed in PLA (bed of 256 mm, e.g. Bambu Lab A1): drawer ×1, drawer lid ×1, fan adapter ×1, duct ×1, floor foot ×17, rim ring ×12. Cut to size (6 mm MDF, laser or CNC): floor plate 783 × 283 mm, lid T 178 × 298 mm, lid R 619 × 298 mm. Other: 92 mm 4-wire PWM fan (12 V, 0.6 A), ESP8266/ESP32, Si7021 humidity sensor, 12 V supply, about 0.8 kg of orange silica per drawer, EPDM foam tape, 8 screws.

Optional printed floor instead of MDF: `placa-1.stl` to `placa-8.stl`, 15 × `pe-pino-38.stl`, 2 × `pe-pino-32.stl`.

## Regenerating the files

Python 3 with `numpy`, `shapely` (2.1+) and `matplotlib`:

```powershell
cd cad
$env:PLATE_TOP = "52"; $env:FEET_H = "40"
python gerar_gaveta.py
python desenho_vault120.py
```

## License

[CC BY-NC-SA 4.0](LICENSE): share and adapt with attribution, non-commercial, same license.
