# Software guide

**Not tested on hardware.** Names of overlays and options were checked against the official Raspberry Pi list.

## What works in principle and what does not

| Function | State |
|---|---|
| Raspberry Pi OS 64-bit on a Pi 5 | Supported by Raspberry Pi |
| Rii keyboard and touchpad | Standard USB keyboard and mouse; no driver needed |
| Display | **BLOCKED.** The ILI9881C driver is in the kernel, but each panel needs its own start-up data. Ask the seller of your panel for a Pi 5 overlay |
| Touch GT911 | Driver `goodix` present; bus and pins depend on your board |
| Audio TLV320AIC3105 | **FAIL.** The driver source exists in the kernel, but it is not switched on in the Pi 5 configuration (6.12 and 6.18) and no overlay exists |
| Battery level, power button, safe shutdown | **BLOCKED.** Firmware and monitor chip are not published |

## Installation

1. Write Raspberry Pi OS (64-bit) with Raspberry Pi Imager. Set user name, Wi-Fi and SSH there.
2. First start on the bench, with an HDMI monitor and the official 27 W supply. No battery, no case.
3. Update: `sudo apt update && sudo apt full-upgrade`, then `sudo rpi-eeprom-update -a`, then restart.
4. Copy the lines you need from `software/config.txt` to `/boot/firmware/config.txt`. Change one thing at a time and restart.
5. Plug in the receiver and check it: `lsusb`, then type.
6. Display, after you have the right overlay: `kmsprint` must list a DSI connector. The original panel type is upright (800 x 1280), so turn the picture in the screen settings.
7. Touch: `ls /dev/input/by-path` and `sudo libinput list-devices`.
8. Power check under load: `vcgencmd get_throttled` must stay `0x0`, and `vcgencmd pmic_read_adc EXT5V_V` shows the input voltage.
9. Temperature: `vcgencmd measure_temp`.

## Safety until battery monitoring exists

Do not run the device unattended on batteries. The Pi cannot see the battery level and will be cut off without shutdown when the converter stops.
