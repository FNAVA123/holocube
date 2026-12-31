# HoloCube

Build a small Wi-Fi desk display from an ESP32-C3 SuperMini, a 1.54-inch screen and a glass beamsplitter. A two-layer carrier replaces jumper wires and a printed enclosure holds the optics in alignment. The small-prism build is estimated at **US$22 in parts**.

[![HoloCube displaying a ringed planet and its moon](docs/cover.png)](docs/HoloCube.mp4)

[Watch the 4K product demo · 60 fps](docs/HoloCube.mp4) · [Schematic](docs/HoloCube.pdf) · [PCB fabrication files](fab/HoloCube.zip) · [Build guide](docs/BUILD.md)

**Revision E · Hardware prototype.** The demo simulates a clock, a calendar reminder and a remote agent reporting progress. These views need firmware. The glass reflects a flat image that appears to float inside the cube. [Read the Wi-Fi design and prototype checklist](docs/WIFI.md).

## Inside the enclosure

[![Populated carrier beside the printed base and removable bezel](docs/hardware.png)](docs/Enclosure.stl)

[Rotate the exploded enclosure](docs/Enclosure.stl) · [Base STL](case/Base.stl) · [Bezel STL](case/Bezel.stl) · [Editable STEP files](case/)

The exploded model is for viewing. Print the base and bezel separately.

The carrier screws into the lower shell. Two integrated ledges support the screen along its sides. An eight-pin socket lets you lift the screen out to reach the controller. The USB-C port on the SuperMini handles power and programming.

| Part | Specification |
| --- | --- |
| Carrier | 27 × 45 mm, two layers, 1.6 mm FR-4, 1 oz copper |
| Display | ST7789, 240 × 240, 3.3 V SPI, 27.72 mm square active area |
| Enclosure | 50 × 50 × 24.94 mm, printed in two parts |
| Optics | 40 mm cube, or 30 mm and 25.4 mm with printed inserts |
| Assembly | Through-hole headers, no jumper wires or battery |

<img src="docs/top.png" width="42%" alt="Component side of the carrier"><img src="docs/bottom.png" width="42%" alt="Solder side of the carrier">

## Parts and estimated cost

Budget **about US$22 per unit** with the small prism, home printing and shared hardware packs. Prices are planning estimates in USD, excluding shipping, taxes, labor and minimum orders. Marketplace links may offer several sizes. Verify the selected variant and pinout.

| Part | Qty | Estimated cost |
| --- | ---: | ---: |
| [ESP32-C3 SuperMini](https://www.aliexpress.com/item/1005012505799144.html) | 1 | $4.59 |
| [1.54-inch ST7789 SPI module](https://www.aliexpress.com/item/1005010193972125.html) | 1 | $4.74 |
| [25.4 mm visible-light beamsplitter](https://www.aliexpress.com/item/1005007550166962.html) | 1 | $6.59 |
| [2.54 mm headers](https://www.electrodragon.com/product/break-away-header/) | 3 male strips and 1 socket, 8 pins each | $0.60 |
| [Plastic screws](https://www.aliexpress.com/wholesale?SearchText=M2+pan+head+self+tapping+screws+4mm+20mm) | 4 each, 2 × 4 and 2 × 20 mm | $0.40 |
| [Carrier PCB](https://jlcpcb.com/) | 1 of 5 | $0.40 |
| [Black PETG](https://www.aliexpress.com/item/1005003057713902.html) | about 40 g | $0.80 |
| [USB-C data cable](https://www.aliexpress.com/item/1005013707869502.html) | 1 | $3.92 |
| **Estimated total** | | **$22.04** |

The 25.4 mm insert has a 23.8 mm window. Keep essential graphics inside a centered 200 × 200 pixel square and check the view from your intended angle. For the full display area, use a [30 or 40 mm cube](https://www.aliexpress.com/item/1005010487327503.html) with adequate clear aperture. Look for a 50R/50T coating for visible light.

## Get the design

```sh
git clone --recurse-submodules https://github.com/FNAVA123/holocube.git
cd holocube
```

Open [HoloCube.kicad_pro](HoloCube.kicad_pro) in KiCad 10. The [case directory](case/) contains editable CadQuery source, STEP models and printable STL files. Start with the [build guide](docs/BUILD.md) for orientation, wiring and mechanical tolerances.

## License

The original HoloCube design files and documentation are dedicated to the public domain under [CC0 1.0 Universal](LICENSE). You can build, modify, manufacture, sell and share them without asking permission or giving credit.

The [SuperMini model](https://github.com/mrtnvgr/KiCad_ESP32-C3-SuperMini) is a separate Git submodule. Its upstream project credits Ulf Hille and RabchikEngineer. CC0 does not apply to third-party material.
