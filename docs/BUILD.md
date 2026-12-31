# HoloCube assembly guide · Revision E

Dimensions are in millimeters. Use the square pad to identify pin 1. The PCB has no rear legend.

## Before ordering

- **U1** — ESP32-C3 SuperMini, 18 × 22.52, 2.54 pitch, 15.24 between rows. With the USB port at the top, the left row from top to bottom must read 5, 6, 7, 8, 9, 10, 20, 21. The right row must read 5V, GND, 3V3, 4, 3, 2, 1, 0. Check that the regulator supports your display and Wi-Fi load. Do not feed the 5V pin separately.
- **J1** — 34 × 44 screen PCB, 1.6 thick, 4.1 total height, centered active area. Header centers are 2 from the front edge. Pin 1 is 8.11 from the right edge with the screen face up and the header nearest you. Select a 3.3 V panel with a logic-enable BLK pin and onboard backlight current limiting. Confirm that the side edges underneath the TFT are clear for the ledges.
- **USB-C** — The receptacle projects 1.5 past the module. The shell has a 13.6 × 6.9 cable recess and an 8.84 × 2.96 inner opening. The modeled axial clearance is only 0.14. Print a trial section and check full insertion with your actual cable.
- **Headers** — Check the assembled height on a flat surface. The socket body is 8.50 high and the male insulator adds 2.54. Different parts can prevent the screen from seating.

## Wiring

| J1 from right to left | TFT | U1 |
| --- | --- | --- |
| 1 | GND | GND |
| 2 | VCC | 3V3 |
| 3 | SCL | GPIO0 · SPI clock |
| 4 | SDA | GPIO10 · MOSI |
| 5 | RES | GPIO7 |
| 6 | DC | GPIO6 |
| 7 | CS | GPIO5 |
| 8 | BLK | 3V3 |

## Print and assemble

1. Print Base.stl and Bezel.stl in matte black PETG with four walls and 0.16 layers. Inspect the 0.45 USB lip in the slicer. Support the USB bridge and bezel overhangs as needed. Print Insert25_4.stl or Insert30.stl only for a smaller prism.
2. Solder U1 onto two straight eight-pin strips with 2.54 spacers beneath the module. Fit the female socket to J1. Trim solder tails under the carrier to about 1. Program and test the controller over its USB port.
3. Solder an eight-pin male header to the underside of the display. Use 0.64 square pins with 6 mating length. With power disconnected, test the connector and check for 11.04 between the boards. Unplug the panel before installing the carrier.
4. Lower the carrier between the ledges. Center the USB port. Use four 2 × 4 plastic-thread screws with heads no wider than 3.5. Check pilot fit before tightening. Stop if the board bows.
5. Align GND with pin 1. Press on the PCB edge above the connector to seat the screen. Both sides must rest on the ledges. Expected clearance above the USB shell is 4.38. Test SPI at 4 MHz initially, then check power and Wi-Fi reception.
6. Fit the bezel. Its four stops leave 0.20 above the display PCB and the frame leaves 0.40 over the glass. Check that nothing presses on the glass. Secure from below with four 2 × 20 plastic-thread screws, head diameter up to 4 and height below 2.
7. Set the prism in its seat. Rotate the coated diagonal to reflect the screen forward. Check image orientation with asymmetric text. Remove the loose prism before moving the unit.

## Rebuild the mechanical model

Install CadQuery 2.8 and KiCad 10. Run the following from the project root after initializing the submodule. Run the last two commands again if you modify the component geometry.

```sh
git submodule update --init --recursive
python3 case/design.py
kicad-cli pcb export step --force -o docs/PCB.step HoloCube.kicad_pcb
python3 case/design.py
```

The last run creates case/Assembly.step and reports the intersection volumes of the PCB assembly with the base and bezel. The reference build returned 0 mm³ for each. The model simplifies the TFT and header contacts and omits screws. These checks do not establish real-world fit.
