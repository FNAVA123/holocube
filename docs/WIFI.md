# Wi-Fi display feasibility

Revision E is an open hardware design. The demo is a visualization. No firmware, cloud account or agent service is bundled.

## What the optics do

The upward-facing TFT reflects in a 45° beamsplitter. The viewer sees a virtual image on a single plane. The planet animation uses shading and occlusion to suggest depth. It is not a volumetric display. Use a black background, avoid ambient reflections and check the image orientation with a test card before setting the display rotation and mirror transform.

## Proposed data path

A [2.4 GHz ESP32-C3](https://www.espressif.com/en/chip-category/esp32-c3-series) can draw the interface locally. Send only the fields that change. A phone, computer or small server can handle calendar permissions and agent APIs.

| View | Update source | Offline behavior |
| --- | --- | --- |
| Clock | [SNTP](https://docs.espressif.com/projects/esp-idf/en/stable/esp32c3/api-reference/system/system_time.html) plus a configured time zone | Keep ticking while powered. After power loss, wait for a valid time source. |
| Next event | HTTPS endpoint returning the next start time and short title | Show the last refresh time and hide expired events. |
| Agent status | [MQTT over TLS](https://docs.espressif.com/projects/esp-idf/en/stable/esp32c3/api-reference/protocols/mqtt.html) with a read-only device subscription | Mark the status stale after the update deadline. Never interpret a timeout as success. |

Keep provider credentials on the server. Give each display narrowly scoped access, validate server certificates and omit private calendar details from the default view. Use USB serial for initial Wi-Fi configuration. Revision E has no accessible navigation buttons once assembled, so automatic rotation or remote controls are the simplest options.

## Practical limits

- One 240 × 240 RGB565 frame takes 115,200 bytes. At 4 MHz SPI, the initial test speed, transferring that frame takes at least 230.4 ms. Update only changing rectangles for clocks and progress indicators. Test higher SPI speeds on hardware before targeting smooth animation. The 60 fps promotional video is not a panel benchmark.
- The small insert's 23.8 mm opening spans about 206 pixels on a 27.72 mm active area. Start with a centered 200 × 200 region and verify the corners. The video shows a 40 mm prism. The US$22 estimate assumes the smaller 25.4 mm option.
- The C3 receives results from remote agents. Running an agent model locally is outside this design.

## First prototype checks

1. Check the module pinout, display logic voltage, backlight current limiting and USB-C fit. Test supply stability at full brightness during Wi-Fi transmissions.
2. Run a color and orientation test at low SPI speed. Check reflections in normal room lighting from the intended viewing position.
3. Compare signal strength and reconnect behavior with the screen and enclosure removed and installed. The TFT sits above the C3 antenna. If range is poor, revisit placement and the antenna clearance.
4. Exercise power loss, Wi-Fi loss, expired events and delayed agent messages. Confirm that stale data cannot be mistaken for a live result.
