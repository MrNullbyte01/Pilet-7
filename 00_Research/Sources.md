# Sources (research date 2026-12-30)

P = primary (Soulscircuit or the maker of the part), S = secondary. Image evidence (V.., U1) is listed in `References/README.md`.

| ID | Source | Used for | Rank |
|---|---|---|---|
| S1 | [Kickstarter campaign](https://www.kickstarter.com/projects/soulscircuit/pilet-opensource-modular-portable-mini-computer/description) | 175 x 125 x 28 mm; Pi 5; 7-inch 1280x800 DSI; ports; TPS61088, 5 A; dual 8000 mAh LiPo; module mechanism to be 3D-printable; files released when units ship | P |
| S2 | Campaign FAQ (read in the earlier rounds) | 29.6 Wh packs, I2C battery monitoring | P |
| S3 | Update #16 | ILI9881C display driver, GT911 touch | P |
| S4 | [Update #18](https://www.kickstarter.com/projects/soulscircuit/pilet-opensource-modular-portable-mini-computer/posts/4569316) | SKRBAGE010 switches, RP2040, QMK/Vial, diffuser and rubber key layer; photo V9 of the real Pilet 7 keyboard PCB | P |
| S6 | Update #20 (April 2026) | Move to the Compute Module 5. **Not reconstructed here** | P |
| S20 | [Mastodon 2024-11-01](https://mastodon.social/@soulscircuit/113408184436137147) | Back panel: CNC aluminium, open GPIO access with a cover, possible kickstand | P |
| S21, S22 | Battery-module schematic: official site crop and [Mastodon 2024-12-04](https://mastodon.social/@soulscircuit/113594947707739079) | Component values and connections. **New: earlier rounds listed this as unpublished** | P |
| S23 | [Mastodon 2025-03-12](https://mastodon.social/@soulscircuit/114150087618190532) | Whole battery PCB: size, connector positions, eFuse | P |
| S24 | [Mastodon 2024-12-13](https://mastodon.social/@soulscircuit/113646025861931402) | ATtiny412 + battery monitor on I2C | P |
| S25, S26 | [Mastodon 2025-02-26](https://mastodon.social/@soulscircuit/114070966905064002) | Audio module: TLV320AIC3105, jack, microphone, two speaker connectors | P |
| S27 | [Mastodon 2025-04-13](https://mastodon.social/@soulscircuit/114331254424518450) | Aluminium chassis as heatsink, custom heatsink, quiet fan | P |
| S28 | Mastodon reply 2024-09-27 | The keyboard of the photographed device is a modified Rii; prototypes printed in PLA | P |
| D1 | Datasheets of 7-inch 1280x800 ILI9881C panels: [LTK070WX40HFM026](https://macrogroup.ru/upload/iblock/b36/o4h4ktn0xur2fzvxm0mdiwmkbkvm9a3w/LTK070WX40HFM026_V0_SPEC_79.pdf), [S070BWX86EP](https://www.cdtech-display.com/wp-content/uploads/2025/08/S070BWX86EP-V1.0-SPEC.pdf), [HSD070GWW5](https://data-modul.com/en/products/product-finder/find-your-tft-display/hsd070gww5-900001-p) | Outline, current. The original panel is still not identified | P |
| D2 | [TPS61088 datasheet](https://www.ti.com/lit/gpn/tps61088) | Reference voltage, current limit, thermal resistance | P |
| D3 | [Raspberry Pi PCIe connector standard](https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-008298-DS-1-pcie-connector-standard.pdf) | 5 V limit, cable rules, detect and enable pins | P |
| D4 | [Raspberry Pi: power measurements](https://www.raspberrypi.com/news/reducing-raspberry-pis-carbon-footprint-with-the-right-low-power-modes/), [launch power figures](https://www.eenewseurope.com/en/power-and-cooling-challenges-of-the-raspberry-pi-5), [idle measurement](https://www.tomshardware.com/reviews/raspberry-pi-5) | 10.1 W stress, about 12 W peak, 2.7 W idle | P, S |
| D5 | 126090 pack listings: [Ufine](https://www.ufinebattery.com/products/3-7-v-8000mah-lithium-ion-battery-126090/), [Ampul](https://ampul.eu/en/battery/4079-li-pol-battery-8000mah-37v-126090), [VTC](https://vtcpowerbrands.pages.dev/Products-List/products/8000mah-lipo-battery/) | 1.6 A, 1C and 3C for the same size | S |
| D6 | [JST PH datasheet](https://www.mouser.com/datasheet/2/813/ePH-2487508.pdf) | 2 A per contact | P |
| D7 | [Heat-set insert table](https://www.albanycountyfasteners.com/media/64/3d/5a/1764619189/heat-set-insert-specs.pdf) | M2.5: OD 4.0, hole 3.7, boss 5.5 | S |
| D8 | [Raspberry Pi firmware overlay list](https://github.com/raspberrypi/firmware/blob/master/boot/overlays/README) and [kernel](https://github.com/raspberrypi/linux) 6.12 and 6.18 | Display, touch and codec driver support | P |
| K1 | Retail listings of the Rii X1 class (web search, 2026-12-30) | Donor body 151 x 59 x 12.5 mm, wireless, own battery. The exact Rii model is not stated by Soulscircuit | S |
| S29 | [Update #24, 2026-12-19](https://www.kickstarter.com/projects/soulscircuit/pilet-opensource-modular-portable-mini-computer/posts/4890801) | Latest status: new CM5 boards received; no files released. Text behind a backer login was not read | P |
| S30 | [GitHub soulscircuit/pilet](https://github.com/soulscircuit/pilet) @ 5ab5bae | The only released hardware: NVMe module. Copied unmodified into `04_Electronics/PCB/NVMe_module_ORIGINAL/` | P |
| S31 | [Product page](https://soulscircuit.com/pilet) | VESA compatibility, rear stand, metal back + fan, Hailo-8L support | P |
| M1 | Raspberry Pi 5 mechanical drawing RP-008347-DS | Board outline, holes, port centres (extracted in the earlier rounds) | P |
| B9 | 126090 LiPo listings (earlier rounds) | 90 x 60 x 12 mm class, 1.6 A rating warning | S |

**Not reachable:** the official YouTube videos asked for a sign-in. Two official videos on Mastodon (V15, V16) were reviewed instead.
