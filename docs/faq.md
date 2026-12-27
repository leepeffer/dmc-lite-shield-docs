# FAQ

### Which replacement driver chip do I buy?
Order **Texas Instruments `AM26C31INE4`** or **`AM26C31IN`** in a **16-pin PDIP (package `N`)**. Surface-mount versions won't fit the sockets. See [Replacing a Driver](hardware/driver-replacement.md).

### Can I plug the RJ45 ports into an Ethernet switch?
**No.** They carry motor signals and +5 V—never Ethernet or PoE. See [Wiring & Connections](hardware/wiring.md).

### Does the shield power my motors?
**No.** The shield sends STEP/DIR control signals only. Each motor needs an external driver and its own motor power supply.

### Does a blue STEP LED prove the motor moved?
**No.** It only shows the shield is sending STEP pulses on that channel—not motor position or driver health. See [LED Indicators](hardware/indicators.md).

### Is the relay a third trigger output besides `LOG1` and `LOG2`?
**No.** `LOG1` drives the relay (`J5` pins 3–4), and `LOG2` drives `J5` pin 2. The relay pins are a voltage-free dry contact.

### Can I wire a physical button to shoot a frame?
**Yes.** Wire a normally-open button between `J5` pin 5 (`SWITCH`) and GND, use firmware with `LOGIC_SWITCH_PIN` enabled, and assign **Shoot** in Dragonframe's **Scene → Triggers**. See [Triggers, Switches & Relay](setup/triggers.md).

### Does the E-stop input cut motor power?
**No.** It sends a firmware stop request to the Arduino. Use an independent physical power cutoff for any rig that could cause injury or drop a load. See [E-Stop Setup](setup/estop.md).

### Is this the same as a Dragonframe DMC-32?
**No.** `dmc-lite` supports 8 STEP/DIR axes and does not include crane virtualization or a physical DMX output port.

### Does this manual apply to V1 boards?
**No.** This manual covers the **V2 socketed DIP** board. V1 uses different RJ45 pinouts (pins 2 & 6 were GND on V1) and soldered drivers. See [Changelog](changelog.md).

### Are the Arduino GIGA, cables, or motor drivers included?
Check your order confirmation or packing list—typically those are sold separately. See [What's in the Box](getting-started/whats-in-the-box.md).
