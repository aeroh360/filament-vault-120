# Filament Vault 120

A 3D-printer filament dry box built inside an **80 × 30 × 50 cm glass aquarium**. It stores **15 spools** lying flat, in 3 towers of 5, at a design target of about 20 % relative humidity, even in a very humid climate. It uses orange silica gel in a quick-swap drawer, one 92 mm fan and PLA-printed parts.

> Documentation is in Brazilian Portuguese ([README.md](README.md) and [docs/](docs)). This page is a summary.

**Status: assembled and running.** The printed floor, printed lid section, glass lid and electronics are installed. Do not wire the fan PWM pin straight to the ESP8266 (it sat at 4.02 V): use a signal diode, see [docs/eletrica.md](docs/eletrica.md). On 2026-12-07 humidity climbed to 38 % and stalled; replacing the silica brought it to 25 % within minutes and **8 %** the same day. Behaviour over several days is still to be observed. See [docs/validacao.md](docs/validacao.md).

## How it works

Air flows in a closed loop:

1. Humid air from the box enters through slits at the top of a **vertical drawer** filled with orange silica.
2. It crosses the silica from top to bottom and leaves through a printed grille at the bottom of the drawer.
3. A 92 mm fan pushes it down through a **square duct** to an 80 × 80 mm window in the **printed floor**.
4. Under the plate there is a 40 mm plenum. From there the air rises through three Ø60 holes, one under each tower, through the spool bores.
5. It leaves through the gaps between spools and returns through the free space at the top to the drawer.

Swapping the silica does not require opening the aquarium: lift the small lid, pull the drawer by its handle and drop in the spare. It takes about a minute.

## Contents

| Folder | What is inside |
|---|---|
| [`stl/`](stl) | Printed parts: drawer, drawer lid, fan adapter, duct, fan sleeve, rim ring, floor plates and feet, lid section |
| [`desenhos/`](desenhos) | Floor plan, lid assembly and the glass order PDF |
| [`cad/`](cad) | Python scripts that generate the STLs and drawings from one set of parameters |
| [`esphome/`](esphome), [`node-red/`](node-red) | ESP8266 firmware and control flow generator |
| [`docs/`](docs) | Design notes, assembly, electronics and validation status (Portuguese) |

## Parts

Printed in PLA (bed of 256 mm, e.g. Bambu Lab A1): drawer ×1, drawer lid ×1, fan adapter ×1, duct ×1, fan sleeve ×1, rim ring ×12, floor `placa-1` to `placa-8`, `pe-pino-38` ×15, `pe-pino-32` ×2, lid halves `tampa-T-A`/`B`, `tala`, `ponte`, and optionally `suporte-ima-tampa` (magnet bracket for a Sonoff SNZB-04 lid-open sensor) and `pe-celular-direito`/`esquerdo` (two lid-top phone feet). Glass: 622 × 302 × 4 mm. Other: 92 mm 4-wire PWM fan (12 V, 0.6 A), ESP8266/ESP32, Si7021 humidity sensor, 12 V supply, about 500 g of orange silica (the drawer holds about 0.8 kg), EPDM foam tape, screws.


## Regenerating the files

Python 3 with `numpy`, `shapely` (2.1+) and `matplotlib`:

```powershell
cd cad
python gerar_gaveta.py
python gerar_piso_teste.py --stl
```

## License

[CC BY-NC-SA 4.0](LICENSE): share and adapt with attribution, non-commercial, same license.
