# FAQ

### Which replacement driver chip do I buy?
**TI `AM26C31INE4`** or **`AM26C31IN`**, **16-pin PDIP**. See [Replacing a Driver](hardware/driver-replacement.md).

### Can I plug the RJ45 ports into an Ethernet switch?
**No.** They carry motor signals and +5 V. Never connect Ethernet or PoE.

### Can I use the RJ45 ports and the DB37 at the same time?
**No.** The board is not designed for this. Both carry the same 8 channels from the same driver chips. See [Use RJ45 or DB37, not both](hardware/wiring.md#one-connector-type).

### Does the shield power my motors?
**No.** Each motor needs an external driver with its own power supply.

### Does a blue STEP LED prove the motor moved?
**No.** It only shows that the shield sends step pulses.

### How many trigger outputs are there?
**Two:** a 5 V logic output (`J5` pin 4) and a dry-contact relay (`J5` pins 5–6). See [Triggers](setup/triggers.md).

### Can I power the board from 12 V? Or 24 V?
**12 V: yes**, at `J5` pins 1 and 2. **24 V: never.** See [12 V Power Input](hardware/power.md).

### Can I use the Dragonframe sketch without changes?
**Yes**, for motors, camera, relay, and logic output. [Turn on](setup/firmware.md#input-settings) E-stop and `SWITCH` if you need them.

### Can I wire a physical button to shoot a frame?
**Yes**, between `J5` pins 7 and 9. See [Pushbutton to shoot a frame](setup/triggers.md#pushbutton-to-shoot-a-frame).

### Does the E-stop input cut motor power?
**No.** It is a firmware stop request. Use a physical power cutoff if your rig could cause injury or drop a load. See [E-Stop Setup](setup/estop.md).

### Is this the same as a Dragonframe DMC-32?
**No.** It has 8 STEP/DIR axes, with no crane virtualization or physical DMX output.

### Does this manual apply to V1 boards?
**No.** V1 has different RJ45 pinouts and soldered drivers. See [Changelog](changelog.md).
