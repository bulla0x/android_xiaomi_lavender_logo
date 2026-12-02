# Lavender Logo Creator

A simple Python tool for creating a custom boot logo (`splash.img`) for the Redmi Note 7 / Note 7S (Lavender).

## Requirements

- Python 3
- Four BMP images with a resolution of 1080×2340
- Custom recovery or fastboot access

## Prepare Your Images

Place these files in the same folder as `lavender_logo.py`:

| File | Screen |
|---|---|
| `slot2.bmp` | Error screen |
| `slot1.bmp` | Fastboot screen |
| `slot0.bmp` | Locked screen |
| `slot3.bmp` | Unlocked screen |

## Create the Logo

Open a terminal in the folder containing the script and images.

On Windows:

```bash
py lavender_logo.py
```

On Linux or if the first command does not work:

```bash
python3 lavender_logo.py
```

The script creates `logo_lavender_by_BULLA.img` in the same folder.


## Flashing

Flash the generated `logo.img` using:

- Custom recovery, or
- Fastboot:

```bash
fastboot flash logo logo.img
```

Reboot your device after flashing:

```bash
fastboot reboot
```

## Important

- `boot.bmp` must be exactly **1080×2340 pixels**.
- `boot.bmp` must be a **24-bit, uncompressed BMP**.
- The output file must be exactly **30343004 bytes**.
- Make sure the script and all four images are in the same folder.
- Flashing at your own risk. Incorrect installation may damage your device.
