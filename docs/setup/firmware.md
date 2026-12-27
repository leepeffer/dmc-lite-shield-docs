# 2. Flash Arduino

The **Arduino GIGA R1 WiFi** runs Dragonframe's **`dmc-lite`** firmware—not the shield itself. Because the GIGA is dual-core, you must upload **two matching sketches**: `dmc_m7` (Main core) and `dmc_m4` (M4 Co-processor).

*(Do not use `DFMoco.ino`—that is older firmware for different hardware.)*

<div class="guide-desktop" markdown>

[![Flashing sequence: get paired sketches, upload M7 to Main core, upload M4 to M4 Co-processor with 1.5MB/0.5MB split, then connect Dragonframe.](../assets/images/flashing-workflow.svg)](../assets/images/flashing-workflow.svg)

</div>

<div class="guide-mobile" markdown>

1. **Get sketches:** Download a preconfigured V2 ZIP below, or copy `dmc/` from Dragonframe.
2. **Upload M7:** Open `dmc_m7.ino` → **Main core** → **1.5MB M7 + 0.5MB M4** → **Upload**.
3. **Upload M4:** Open `dmc_m4.ino` → **M4 Co-processor** → **1.5MB M7 + 0.5MB M4** → **Upload**.
4. **Connect:** Open Dragonframe → **Scene → Connections → dmc-lite**.

[Open full diagram](../assets/images/flashing-workflow.svg)

</div>

## Option A: Preconfigured V2 downloads { #ready-to-upload-v2-sketches }

The fastest way to get started. Each ZIP includes matched `dmc_m7` and `dmc_m4` folders with E-stop and the external `SWITCH` button already enabled—no code edits needed. For **V2 socketed DIP + GIGA R1 only** *(not V1)*.

### First five V2 boards (swapped pinouts) { #first-five-v2-boards-swapped-pinouts }

!!! warning "Only for the first five V2 boards"
    The first five V2 boards have swapped Arduino header pinouts and **must** use this package. External wiring (RJ45, DB37, J5, J6) is unchanged. Do not use standard-pin downloads or manual pin edits on these boards—and do not use this package on standard V2 or V1 boards.

- **[Download: First five V2 boards — normally-open E-stop (ZIP)](../downloads/dmc-lite-v2-first-five-swapped-pinouts-2026-11-09-normally-open.zip)**
- Corrects all 8 STEP/DIR pairs, camera, relay/LOG2, E-stop (`D49`), and `SWITCH` (`D48`).
- Upload **both** `dmc_m7` and `dmc_m4` (M7 alone won't fix motor pins), then **unplug all power (including USB)** and reconnect before testing. See `START-HERE.txt` inside the ZIP and the [pin mapping table](../hardware/wiring.md#giga-signals-for-firmware-configuration).

### Standard V2 boards

Pick the ZIP that matches your E-stop switch wiring (E-stop on `D48`, `SWITCH` on `D49`):

| Download | E-stop behavior |
|---|---|
| [Normally-open E-stop (ZIP)](../downloads/dmc-lite-v2-2026-11-05-normally-open.zip) | Contact **closes** to stop |
| [Normally-closed E-stop (ZIP)](../downloads/dmc-lite-v2-2026-11-05-normally-closed.zip) | Contact **opens** to stop *(unwired = stays stopped)* |

Extract the ZIP while keeping its folder structure intact, then follow the upload steps below.

---

## Upload both cores in Arduino IDE

1. **Install board support.** Open [Arduino IDE](https://www.arduino.cc/en/software/) → **Boards Manager**, search for **Arduino Mbed OS Giga Boards**, and install it *(tested with version **4.5.0**)*.
2. **Connect the GIGA.** Turn off motor power, disconnect external trigger loads, and plug the GIGA's **USB-C** port into your computer with a data cable.
3. **Select board & port.** Choose **Tools → Board → Arduino Mbed OS Giga Boards → Arduino GIGA R1**, then select the board under **Tools → Port**. Close Dragonframe and Serial Monitor so the port isn't busy.
4. **Upload M7:**
    - Open `dmc_m7/dmc_m7.ino`.
    - Set **Tools → Target core → Main core**.
    - Set **Tools → Flash split → 1.5MB M7 + 0.5MB M4**.
    - Click **Upload** (→), *not* Verify (✓). Wait until it finishes.
5. **Upload M4:**
    - Open `dmc_m4/dmc_m4.ino` from the **same folder**.
    - Re-check **Board** and **Port** (new IDE windows can reset them).
    - Set **Tools → Target core → M4 Co-processor**.
    - Keep **Tools → Flash split → 1.5MB M7 + 0.5MB M4**.
    - Click **Upload** (→) and wait until it finishes.

| Sketch | Target core | Flash split |
|---|---|---|
| `dmc_m7/dmc_m7.ino` | Main core | `1.5MB M7 + 0.5MB M4` |
| `dmc_m4/dmc_m4.ino` | M4 Co-processor | `1.5MB M7 + 0.5MB M4` |

Once both uploads succeed, close Serial Monitor and follow [First Motor Movement](dragonframe.md) to connect in Dragonframe.

---

## Option B: Use Dragonframe's built-in sketches { #v2-input-and-output-settings }

Prefer to configure Dragonframe's bundled sketches yourself? *(Standard V2 pin mapping only—not for the first five boards.)*

### 1. Copy the `dmc` folder from Dragonframe

Copy the **entire** `dmc` folder (not just the `.ino` files) to a writable location like `Documents`:

=== "macOS"
    In Finder, press **Shift–Command–G** and open:
    ```text
    /Applications/Dragonframe 2026/Resources/Arc Motion Control/dmc/
    ```
    *(Adjust `Dragonframe 2026` if your installed version folder has a different name.)*

=== "Windows"
    Open your Dragonframe installation folder (right-click the shortcut → **Properties → Open File Location**), then navigate to:
    ```text
    Resources\Arc Motion Control\dmc\
    ```

=== "Linux"
    In your Dragonframe installation directory, open:
    ```text
    Resources/Arc Motion Control/dmc/
    ```
    *(Search for `dmc_m7.ino` if you aren't sure where the package installed.)*

### 2. Enable V2 inputs in `config.h`

Open `dmc_m7/dmc_m7.ino` in Arduino IDE, switch to the **`config.h`** tab, and locate `#ifdef ARDUINO_ARCH_MBED_GIGA` *(do not edit the Portenta section)*.

Uncomment (remove `//` from) the inputs you plan to use:

```cpp
#define KILL_SWITCH_PIN D48     // E-stop (J5 pin 6 to GND)
#define LOGIC_SWITCH_PIN D49    // External button (J5 pin 5 to GND)
```

If your E-stop switch is **normally closed** (Dragonframe 2026 sketches), also uncomment:

```cpp
#define KILL_SWITCH_NORMALLY_CLOSED 1
```

Leave all other standard V2 pins untouched—**relay (`LOGIC_OUT_0 D40`), `LOG2` (`LOGIC_OUT_1 D41`), differential outputs, LEDs, and camera (`D52`/`D53`) work out of the box** with no M4 edits.

Save and upload both cores using the [upload steps above](#upload-both-cores-in-arduino-ide). *(If matching M4 firmware is already installed, changing only `config.h` only requires re-uploading M7.)*

---

## Upload troubleshooting

| Problem | What to check |
|---|---|
| No GIGA port listed | Use a USB **data** cable on the GIGA's USB-C port; try another USB port |
| Port busy / access denied | Disconnect Dragonframe and close Arduino Serial Monitor |
| Target core or flash split missing | Install **Arduino Mbed OS Giga Boards** and select **Arduino GIGA R1** |
| Missing file compile errors | Copy the entire `dmc` folder with all supporting files from one release |
| Uploads succeed, won't connect | Confirm **both** `dmc_m7` and `dmc_m4` were uploaded to their matching cores with the `1.5MB + 0.5MB` split |

**Stuck upload?** Double-press the GIGA's **RST** button to enter bootloader/DFU mode, re-select the port, and upload again. See [Arduino's GIGA recovery guide](https://docs.arduino.cc/tutorials/giga-r1-wifi/cheat-sheet).
