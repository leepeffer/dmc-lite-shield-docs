# 2. Flash Arduino

The GIGA has two cores. Upload **two matching sketches**: `dmc_m7` and `dmc_m4`. Do not use `DFMoco.ino`.

<div class="guide-desktop" markdown>

[![Flashing sequence: get paired sketches, upload M7 to Main core, upload M4 to M4 Co-processor with 1.5MB/0.5MB split, then connect Dragonframe.](../assets/images/flashing-workflow.svg)](../assets/images/flashing-workflow.svg)

</div>

<div class="guide-mobile" markdown>

1. Get the sketches
2. Upload M7 to **Main core**
3. Upload M4 to **M4 Co-processor**
4. Connect Dragonframe

[Open full diagram](../assets/images/flashing-workflow.svg)

</div>

## Option A: Preconfigured downloads { #ready-to-upload-sketches }

E-stop and `SWITCH` are already on. Use only on Rev 2.1 boards: a **9-pin** `J5` terminal, marked **`DMC Lite · Rev 2.1`**. Choose the ZIP that matches your E-stop contact:

| Download | E-stop behavior |
|---|---|
| [Normally-open E-stop (ZIP)](../downloads/dmc-lite-rev-2-1-2026-12-27-normally-open.zip) | Contact **closes** to stop |
| [Normally-closed E-stop (ZIP)](../downloads/dmc-lite-rev-2-1-2026-12-27-normally-closed.zip) | Contact **opens** to stop *(unwired = stays stopped)* |

The ZIPs use the Dragonframe 2026 sketches. For a newer version, use [Option B](#input-settings).

Extract the ZIP and keep its folder structure.

---

## Upload both cores in Arduino IDE

1. **Install board support.** In [Arduino IDE](https://www.arduino.cc/en/software/), open **Boards Manager** and install **Arduino Mbed OS Giga Boards** *(tested with **4.5.0**)*.
2. **Connect the GIGA.** Turn off motor power and disconnect trigger loads. Connect **USB-C** with a data cable.
3. **Select the board and port.** Choose **Tools → Board → Arduino Mbed OS Giga Boards → Arduino GIGA R1**, then **Tools → Port**. Close Dragonframe and Serial Monitor.
4. **Upload both sketches** from the same folder, M7 first. For each one, set the **Tools** options below and click **Upload** (→), *not* Verify (✓). Check board and port again in the second window.

| Sketch | Target core | Flash split |
|---|---|---|
| `dmc_m7/dmc_m7.ino` | Main core | `1.5MB M7 + 0.5MB M4` |
| `dmc_m4/dmc_m4.ino` | M4 Co-processor | `1.5MB M7 + 0.5MB M4` |

Next: [First Motor Movement](dragonframe.md).

---

## Option B: Use Dragonframe's built-in sketches { #input-settings }

Dragonframe's sketch works **without changes** for motors, camera, relay, and logic output. Edit it only to turn on E-stop or `SWITCH`.

### 1. Copy the `dmc` folder from Dragonframe

Copy the **entire** `dmc` folder to a writable location, such as `Documents`:

=== "macOS"
    In Finder, press **Shift–Command–G** and open:
    ```text
    /Applications/Dragonframe 2027/Resources/Arc Motion Control/dmc/
    ```
    *(Change `2027` to your version.)*

=== "Windows"
    Right-click the Dragonframe shortcut → **Properties → Open File Location**, then open:
    ```text
    Resources\Arc Motion Control\dmc\
    ```

=== "Linux"
    In the Dragonframe installation folder, open:
    ```text
    Resources/Arc Motion Control/dmc/
    ```

### 2. Turn on inputs in `config.h` (optional)

Open `dmc_m7/dmc_m7.ino` and select the **`config.h`** tab. Under `#ifdef ARDUINO_ARCH_MBED_GIGA` *(not the Portenta section)*, remove `//` from the inputs you use:

```cpp
#define KILL_SWITCH_PIN D48     // E-stop (J5 pin 8 to pin 9)
#define LOGIC_SWITCH_PIN D49    // External button (J5 pin 7 to pin 9)
```

For a **normally-closed** E-stop, also uncomment:

```cpp
#define KILL_SWITCH_NORMALLY_CLOSED 1
```

Do not change other [pins](../hardware/wiring.md#giga-signals-for-firmware-configuration) or the M4 sketch. Save, then [upload both cores](#upload-both-cores-in-arduino-ide). For later `config.h` changes, upload only M7.

---

## Upload troubleshooting

| Problem | What to check |
|---|---|
| No GIGA port listed | Use a USB **data** cable; try another port |
| Port busy / access denied | Close Dragonframe and Serial Monitor |
| Target core or flash split missing | Install **Arduino Mbed OS Giga Boards** and select **Arduino GIGA R1** |
| Missing file compile errors | Copy the entire `dmc` folder |
| Uploads succeed, won't connect | Upload **both** sketches with the settings above |

**Stuck upload?** Double-press **RST** on the GIGA, select the port again, and upload. See [Arduino's recovery guide](https://docs.arduino.cc/tutorials/giga-r1-wifi/cheat-sheet).
