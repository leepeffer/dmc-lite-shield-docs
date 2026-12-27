# 2. Flash Arduino

The **Arduino GIGA R1 WiFi** runs Dragonframe's **`dmc-lite`** firmware—not the shield itself. Because the GIGA is dual-core, you must upload **two matching sketches**: `dmc_m7` (Main core) and `dmc_m4` (M4 Co-processor).

*(Do not use `DFMoco.ino`—that is older firmware for different hardware.)*

<div class="guide-desktop" markdown>

[![Flashing sequence: get paired sketches, upload M7 to Main core, upload M4 to M4 Co-processor with 1.5MB/0.5MB split, then connect Dragonframe.](../assets/images/flashing-workflow.svg)](../assets/images/flashing-workflow.svg)

</div>

<div class="guide-mobile" markdown>

1. **Get sketches:** Download a preconfigured ZIP below, or copy `dmc/` from Dragonframe.
2. **Upload M7:** Open `dmc_m7.ino` → **Main core** → **1.5MB M7 + 0.5MB M4** → **Upload**.
3. **Upload M4:** Open `dmc_m4.ino` → **M4 Co-processor** → **1.5MB M7 + 0.5MB M4** → **Upload**.
4. **Connect:** Open Dragonframe → **Scene → Connections → dmc-lite**.

[Open full diagram](../assets/images/flashing-workflow.svg)

</div>

## Option A: Preconfigured downloads { #ready-to-upload-sketches }

The fastest way to start. Each ZIP has matched `dmc_m7` and `dmc_m4` folders with E-stop and the external `SWITCH` button already on. No code edits are necessary. Use them only on boards marked **Rev 3**.

Choose the ZIP that matches your E-stop contact:

| Download | E-stop behavior |
|---|---|
| [Normally-open E-stop (ZIP)](../downloads/dmc-lite-rev-3-2026-12-27-normally-open.zip) | Contact **closes** to stop |
| [Normally-closed E-stop (ZIP)](../downloads/dmc-lite-rev-3-2026-12-27-normally-closed.zip) | Contact **opens** to stop *(unwired = stays stopped)* |

These ZIPs use the Dragonframe 2026 sketches. To use the sketches from a newer Dragonframe version, follow [Option B](#input-settings).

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

## Option B: Use Dragonframe's built-in sketches { #input-settings }

Dragonframe's own sketch works with this shield **without changes** for motors, camera, relay, and logic output. Edit it only to turn on E-stop or the `SWITCH` button.

### 1. Copy the `dmc` folder from Dragonframe

Copy the **entire** `dmc` folder (not just the `.ino` files) to a writable location like `Documents`:

=== "macOS"
    In Finder, press **Shift–Command–G** and open:
    ```text
    /Applications/Dragonframe 2027/Resources/Arc Motion Control/dmc/
    ```
    *(Adjust `Dragonframe 2027` if your installed version folder has a different name.)*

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

### 2. Turn on inputs in `config.h` (optional)

Open `dmc_m7/dmc_m7.ino` in Arduino IDE, switch to the **`config.h`** tab, and locate `#ifdef ARDUINO_ARCH_MBED_GIGA` *(do not edit the Portenta section)*.

Uncomment (remove `//` from) the inputs you plan to use:

```cpp
#define KILL_SWITCH_PIN D48     // E-stop (J5 pin 8 to pin 9)
#define LOGIC_SWITCH_PIN D49    // External button (J5 pin 7 to pin 9)
```

If your E-stop switch is **normally closed**, also uncomment:

```cpp
#define KILL_SWITCH_NORMALLY_CLOSED 1
```

Do not change other pins. The M4 sketch needs no edits. See the [full pin table](../hardware/wiring.md#giga-signals-for-firmware-configuration).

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
