# Nevermore StealthMax Assembly Manual

<img src="../../assets/renders/sm_250_300_comparison.png" alt="StealthMax S (250) and StealthMax (300)" width="70%">

One manual for both sizes and both mounts. Steps apply to every build unless tagged:

| Tag | Applies to |
| --- | --- |
| **[300]** | Regular StealthMax (about 300 mm across) |
| **[S]** | StealthMax S (about 250 mm across) |
| **[BPM]** | Back Panel Mount (Voron 2.4 / Trident rear panel cutout) |
| **[DOPM]** | Direct On Panel Mount (any flat panel) |

Printed file names start with `M_` **[300]** or `S_` **[S]**. This manual leaves out the prefix (e.g. `2.0_MainChamber` = `M_2.0_MainChamber.stl` or `S_2.0_MainChamber.stl`). Files with no prefix are the same for both sizes.

**Video:** [FYSETC's build of a Back Panel Mount StealthMax](https://www.youtube.com/watch?v=hYod_lFw8lQ) (YouTube).

**Contents:**
[1. Before you start](#1-before-you-start) ·
[2. Parts](#2-parts) ·
[3. Print and prepare](#3-print-and-prepare) ·
[4. Lid](#4-lid) ·
[5. Main chamber](#5-main-chamber) ·
[6. Electronics](#6-electronics) ·
[7. Flow chamber](#7-flow-chamber) ·
[8. Carbon basket](#8-carbon-basket) ·
[9. Final assembly](#9-final-assembly) ·
[10. Mounting](#10-mounting) ·
[11. Power-up and software](#11-power-up-and-software)

---

## 1. Before you start

| | **[300]** StealthMax | **[S]** StealthMax S |
| --- | --- | --- |
| Footprint (lid Ø) | ~300 mm | ~250 mm |
| Print bed needed for the parts | 300×300 mm | 250×250 mm |
| Carbon | 2.0 L | 1.4 L |
| HEPA | 2× HEPA filter for Xiaomi Mijia G1 | 1× Nevermore HEPA filter |
| Fan | Delta BFB0712HF | Delta KFB0612HAFDB (60 mm, quieter) |
| Lid panel | 250×3 mm round acrylic | 200×3 mm round acrylic |
| Sensor pairs | Stacked (soldered on top of each other) | **Not** stacked |

**Tools:** soldering iron with heat-set insert tip, hex keys (1.5/2.0/2.5 mm), flush cutters, super glue, Phillips screwdriver.
Self-sourced electronics also need DuPont and JST-PH crimpers. **[DOPM]** also needs a drill, 40 mm hole saw and 3 mm drill bit.

**Not included in kits:** printed parts, carbon, power supply.

> **⚠ Power:** The fan runs directly on the input voltage. Use a **12 V DC** supply (≥1.5 A) or a 12 V fan port on your printer board.
> Some kits (e.g. FYSETC/West3D) say 24 V input works. Only use 24 V if your kit's documentation confirms the fan is fed through a 12 V step-down.

---

## 2. Parts

### 2.1 Printed parts

Get the STLs from the [Print Guide](https://bit.ly/NevermoreStealthMaxPrintGuide) (pick your size and mount; it downloads them all) or from [`STLs/`](../../STLs).

| Group | Part | Qty | Notes |
| --- | --- | --- | --- |
| Mount **[BPM]** | `0a.0_VoronExhaustFitting_BPM`, `0a.1_BackPanelMount_BPM`, `0a.2_BackPanelMountCover_BPM` | 1 each | |
| Mount **[DOPM]** | `0b.0_ChamberExhaustConnection_DOPM`, `0b.2_ExhaustPipe_DOPM` | 1 each | |
| | `0b.1_DirectOnPanelMountScrew_DOPM` | 4 | one per intake hole |
| Flow chamber **[BPM]** | `1a.0_FlowChamber_BPM`, `1a.1_AirExhaustWheel_BPM` | 1 each | |
| Flow chamber **[DOPM]** | `1b.0_FlowChamber_DOPM`, `1b.1_RemovableAirDuct_DOPM` | 1 each | |
| Flow chamber | `1.2_AirExhaustSlider`, `1.4a_CableEntryCap_M8Barrel` | 1 each | |
| | `1.3a_BowdenCap_Closed` + `1.3b_BowdenCap_Open` | 1 + 1 | or 2× Closed if no filament passes through |
| | `1.6_PCBSpacer` | 4 | |
| Main chamber | `2.0_MainChamber`, `2.1_CarbonBasket`, `2.2b_CarbonBasketLid_noHandles`, `2.3_HEPACover` | 1 each | |
| | `2.6a_PicoAccessLatch`, `2.7_IntakeSensorStackAccessLatch`, `2.8_BowdenTubeAccessLatch` | 1 each | |
| | `2.9_CarbonBasketLidHandle_Spare` | 2 | |
| | `M_2.5a_LogoCap` **[300]** / `S_2.5_SensorHolder` **[S]** | 1 | holds the exhaust sensors |
| | `S_2.4_HEPASeaterStick` **[S]** | 1 | tool |
| Lid | `3.0_LidFrame`, `3.1_LidPanelHolder`, `3.2_LidFrontHinge` | 1 each | |
| | `3.3_LidLatch` | 3 | |

### 2.2 Hardware

Totals from the official [BOM / Sourcing Guide](https://bit.ly/NevermoreStealthMaxBOM). Kits ship spares, so leftover screws are normal.

| Item | 300 BPM | 300 DOPM | S BPM | S DOPM |
| --- | :-: | :-: | :-: | :-: |
| M3×D5×L4 heat-set insert | 28 | 26 | 30 | 26 |
| M3×6 BHCS | 24 | 22 | 26 | 24 |
| M3×10 BHCS | 6 | 2 | 7 | 1 |
| M3×12 SHCS | 7 | 1 | 2 | 1 |
| M3×16 SHCS | 1 | – | 1 | – |
| M3×20 SHCS | 2 | – | 2 | – |
| M3×25 SHCS ¹ | 4 | 4 | 4 | 4 |
| M2×4 FHCS | 3 | 3 | 3 | 3 |
| M2×6 self-tapping | 4 | 4 | 4 | 4 |
| M3 T-nut (hammerhead/roll-in), 2020 | 2 | – | 2 | – |
| Pneumatic fitting PC4-M10 | 1 | 1 | 1 | 1 |
| 3 mm sponge cord | 1 m | 1 m | 1 m | 1 m |
| Acrylic panel, 3 mm | 250 mm | 250 mm | 200 mm | 200 mm |

¹ **[DOPM]** M3×28 is better for the two panel screws on a 3 mm panel (cut down an M3×30).

**Electronics (all builds):** Raspberry Pi Pico W, 2× BME280, 2× SGP40 (or SGP30), Matek MBEC6S (or MBEC2A) step-down, M8 threaded DC jack, right-angle 2.54 mm header strip, 5× 4-pin + 1× 5-pin DuPont housings, 1× 4-pin JST-PH housing, heat shrink. Wire lengths are in [6.3](#63-wiring-harness).

> **Kit note:** The FYSETC kit sold by West3D comes with the Pico, sensors and step-down already fitted with headers, plus pre-made cables. Skip any soldering or crimping step your kit has already done, and check the result against the wiring in [6.1](#61-wiring-reference).

---

## 3. Print and prepare

### 3.1 Print settings

**Material:** use a heat-resistant filament. **ABS or ASA** is what the StealthMax docs assume: the main chamber was prototyped in a low-warp ABS+, and the warping tips below are written for ABS. The sister [Nevermore Micro](https://github.com/nevermore3d/Nevermore_Micro#getting-started) is "made for ABS/PC/PETG", so PC and PETG also work. Avoid PLA, because it softens in a heated chamber.

Normal Voron settings: 0.2 mm layers, 0.4–0.45 mm line width, 3 walls, 15 % infill, **no slicer supports** (built-in supports are in the models), shrinkage compensation off.

- **Lid frame and panel holder:** 4–5 walls (they compress the foam cord).
- **Lid latches:** 6–7 walls, print standing upright as shown, gap fill **off**, outer walls first, thick bridges **off**.
- **Main chamber:** warps easily. Run the bed 5–10 °C hotter, clean the plate, use glue stick for ABS, and clamp or tape the spring steel when the part is within 50 mm of the edge.

<img src="../../assets/docs/installation/latch_print_orientation.png" alt="Lid latch print orientation" width="45%">

### 3.2 Remove built-in supports

Remove the green material from the main chamber, lid frame and flow chamber.

<img src="../../assets/docs/BPM/supports_mainchamber.png" alt="Main chamber supports" width="32%"> <img src="../../assets/docs/BPM/supports_lidframe.png" alt="Lid frame supports" width="32%"> <img src="../../assets/docs/BPM/supports_flowchamber.png" alt="Flow chamber supports" width="32%">

> **[DOPM]** Leave the five cross pieces in the flow chamber's 40 mm holes until you have drilled your panel (section 10B). They are your drill guide.

### 3.3 Heat-set inserts

Install inserts at every circled hole.

| Part | [300 BPM] | [DOPM] |
| --- | :-: | :-: |
| `3.2_LidFrontHinge` | 2 | 2 |
| Flow chamber | 16 | 13 |
| `2.0_MainChamber` | 6 | 6 |
| `2.1_CarbonBasket` | 2 | 2 |
| `0a.0_VoronExhaustFitting_BPM` | 2 | – |
| `0b.0_ChamberExhaustConnection_DOPM` | – | 2 |
| `1b.1_RemovableAirDuct_DOPM` | – | 1 |

**[S]** uses the same locations. Totals are in [2.2](#22-hardware).

<img src="../../assets/docs/BPM/heatset_flowchamber.png" alt="Flow chamber inserts" width="48%"> <img src="../../assets/docs/BPM/heatset_mainchamber.png" alt="Main chamber inserts" width="48%">
<img src="../../assets/docs/BPM/heatset_lidfronthinge.png" alt="Lid front hinge inserts" width="32%"> <img src="../../assets/docs/BPM/heatset_carbonbasket.png" alt="Carbon basket inserts" width="32%"> <img src="../../assets/docs/BPM/heatset_voronexhaustfitting.png" alt="Voron exhaust fitting inserts" width="32%">

**[DOPM]** has different flow chamber positions, plus the air duct and exhaust connection:

<img src="../../assets/docs/DOPM/dopm_prep_insert_flowchamber1_300.png" alt="DOPM flow chamber inserts" width="32%"> <img src="../../assets/docs/DOPM/dopm_prep_insert_removableairduct_300.png" alt="DOPM air duct insert" width="32%"> <img src="../../assets/docs/DOPM/dopm_prep_insert_chamberexhaustconnection_300.png" alt="DOPM exhaust connection inserts" width="32%">

---

## 4. Lid

1. Attach `3.2_LidFrontHinge` to `3.1_LidPanelHolder` with **2× M3×25 SHCS**. Don't overtighten, because these thread into plastic.
2. Flip the holder and press the acrylic panel fully into the center.
3. Set `3.0_LidFrame` into the holder with the notches aligned, then rotate it to lock.

<img src="../../assets/docs/DOPM/lid_assembly_fronthinge_300.png" alt="Hinge on panel holder" width="32%"> <img src="../../assets/docs/DOPM/lid_assembly_acrylicpanel_300.png" alt="Acrylic panel inserted" width="32%"> <img src="../../assets/docs/DOPM/lid_assembly_lidframe_rotate_300.png" alt="Lid frame locked" width="32%">

---

## 5. Main chamber

1. Break each `3.3_LidLatch` loose until it rotates freely. Two bolts used as levers make this easier.
2. Mount the 3 latches to the main chamber at the double inserts near the top, using **2× M3×6 BHCS** each.
3. Glue the 3 mm sponge cord into the groove around the rim with a thin line of super glue.
4. Optional: dry-fit the lid and check that all latches close. The hinge gets attached in step 9.

<img src="../../assets/docs/DOPM/mainchamber_assembly_lidlatches_300.png" alt="Latches mounted" width="32%"> <img src="../../assets/docs/installation/sponge_cord_glue.png" alt="Gluing sponge cord" width="30%"> <img src="../../assets/docs/DOPM/mainchamber_lid_dryfit_300.png" alt="Lid dry fit" width="32%">

---

## 6. Electronics

### 6.1 Wiring reference

<img src="../../assets/docs/installation/wiring_schematic.png" alt="Wiring schematic" width="100%">

*The GC9A01 display shown top-left is an add-on. Ignore it.*

| Connection | Pico pin (GPIO) | Wire |
| --- | --- | --- |
| Fan PWM | 17 (GP13) | violet |
| Fan RPM (tach) | 20 (GP15) | brown |
| Intake sensors SDA / SCL | 26 (GP20) / 27 (GP21) | yellow / pink |
| Exhaust sensors SDA / SCL | 24 (GP18) / 25 (GP19) | blue / gray |
| Sensor GND (both pairs) | 23 (GND) | black ×2 |
| Sensor 3V3 (both pairs) | 36 (3V3 OUT) | green ×2 |
| Step-down 5 V out → Pico | 39 (VSYS) / 38 (GND) | red / black |
| DC jack 12 V → fan + step-down input | – | red / black |

### 6.2 Firmware

Flash the Pico **before** installing it, following the [Nevermore Controller guide](https://github.com/SanaaHamel/nevermore-controller#guide-setup):

1. Hold **BOOTSEL** and plug the Pico into a computer over USB.
2. Copy the latest `.uf2` firmware onto the `RPI-RP2` drive. The Pico reboots when the copy finishes.

### 6.3 Wiring harness

Skip the parts your kit already includes.

1. **Pico:** solder right-angle headers: 4-pin at pins 17–20, 5-pin at pins 23–27, 4-pin at pins 36–39.
2. **Step-down:** solder a right-angle 4-pin header.
3. **Sensors:**
    - **[300]** Solder a straight 4-pin header to each BME280, then stack an SGP40 on top and solder it. Use little solder so the DuPont plug still fits.
    - **[S]** Do **not** stack the boards. Join each BME280 to its SGP40 with short 4-wire jumpers (VIN–VIN, GND–GND, SCL–SCL, SDA–SDA). The exhaust pair sits back-to-back in `S_2.5_SensorHolder`.
4. Crimp or solder the harness below (AWG26 signal, AWG24 power):

| Harness | Wires (length) | End A | End B |
| --- | --- | --- | --- |
| Sensor IN | yellow, pink, black, green (325 mm) | 4-pin DuPont → intake sensors | SDA/SCL → Pico 5-pin; GND/3V3 → see step 5 |
| Sensor OUT | blue, gray, black, green (300 mm) | 4-pin DuPont → exhaust sensors | SDA/SCL → Pico 5-pin; GND/3V3 → see step 5 |
| Fan | violet, brown (100 mm) + red, black (200 mm) | 4-pin JST-PH → fan | violet/brown → 4-pin DuPont (Pico 17/20); red/black → step-down input |
| DC jack | red, black (75 mm) | M8 DC jack, through `1.4a_CableEntryCap_M8Barrel` | step-down input |
| Pico power | red, black (50 mm) | step-down 5 V out | 4-pin DuPont (Pico 38/39) |

5. Leave the two black and two green sensor wires uncrimped for now. They get doubled up in section 7.

<img src="../../assets/docs/DOPM/dopm_electronics_pi_pico_soldered.png" alt="Pico headers" width="32%"> <img src="../../assets/docs/installation/sensor_stack_300.jpg" alt="[300] stacked sensors" width="28%"> <img src="../../assets/docs/DOPM/dopm_electronics_dupont_jst_m8_buck_pico.png" alt="Power and fan harness" width="32%">

---

## 7. Flow chamber

Lay the flow chamber (`1a.0` **[BPM]** or `1b.0` **[DOPM]**) inside-up.

1. Route the power harness and connect the step-down converter. **Check polarity twice, because reversed wiring kills the Pico.**
2. Press `1.4a_CableEntryCap_M8Barrel` into its slot. If it's tight, shave 0.3–0.5 mm from both inner sides of the slot.
3. Route the sensor-in harness and the sensor-out harness through their channels.
4. Crimp both **black** wires into one DuPont pin and both **green** wires into one pin. Put the green pin in the Pico power plug (pin 36). Put the black pin in the 5-pin plug with yellow, pink, gray and blue.
5. Plug all three connectors into the Pico. Tuck the wires underneath (tape helps), then fix the Pico on **4× `1.6_PCBSpacer`** with **4× M2×6 self-tapping** screws. Snug only.
6. Fasten the intake sensors with **M3×10 BHCS**.
7. Break the fan-wire pin out of the center of the flow chamber and keep it.
8. Hold the fan in place, flip the chamber and fix the fan with **3× M2×4 FHCS**. M2 screws strip easily, so go gently.
9. Connect the fan to the JST-PH plug. Route the cable through its channel and secure it with the fan-wire pin (`1.5_FanWirePin_Spare` if you lose it).
10. **[BPM]** Insert `1a.1_AirExhaustWheel_BPM`. **[DOPM]** Slide in `1b.1_RemovableAirDuct_DOPM`.
11. Slide in `1.2_AirExhaustSlider`.

<img src="../../assets/docs/DOPM/dopm_flowchamber_power_harness_routed.png" alt="Power harness routed" width="32%"> <img src="../../assets/docs/DOPM/dopm_flowchamber_pico_connected.png" alt="Pico connected" width="32%"> <img src="../../assets/docs/DOPM/dopm_flowchamber_fan_fastened.png" alt="Fan fastened" width="32%">

Check your wiring against this photo before you close the chamber:

<img src="../../assets/docs/DOPM/dopm_flowchamber_electronics_complete.png" alt="Flow chamber complete" width="60%">

---

## 8. Carbon basket

1. Push each `2.9_CarbonBasketLidHandle_Spare` into the lid. Lock it from the back with a piece of 1.75 mm filament and trim the excess.
2. Place the lid on the basket using the orientation marks. Don't screw it down yet.

<img src="../../assets/docs/DOPM/carbonbasket_lidhandle_inserted.png" alt="Handle inserted" width="32%"> <img src="../../assets/docs/DOPM/carbonbasket_lidhandle_filament.png" alt="Filament lock" width="32%"> <img src="../../assets/docs/DOPM/carbonbasket_lidhandle_lid_orientation.png" alt="Lid orientation" width="32%">

---

## 9. Final assembly

1. Feed the sensor-out harness up through the bottom of the main chamber into the center.
2. Fit the three access latches (`2.6a`, `2.7`, `2.8`). Fasten the main chamber to the flow chamber with **12× M3×6 BHCS**.
3. **[BPM]** Fix the exhaust wheel with **1× M3×16 SHCS**.
4. Loosen the lid hinge a little so it swings freely. Screw it to the main chamber with **2× M3×6 BHCS**.
5. Insert the carbon basket at an angle with its tabs in the notches, then rotate it to lock.
6. Mount the exhaust sensors:
    - **[300]** Fix the sensor stack to `M_2.5a_LogoCap` with **M3×10 BHCS**. Flip the cap and press it into the center.
    - **[S]** Slide the boards into `S_2.5_SensorHolder` and clip the holder into the center.
7. Insert the HEPA filter(s):
    - **[300]** 2× Mijia G1.
    - **[S]** 1× Nevermore HEPA. Press it fully home with `S_2.4_HEPASeaterStick`.
8. Snap on `2.3_HEPACover`. Screw the basket lid down with **2× M3×6 BHCS**.
9. Screw the PC4-M10 fitting into `1.3b_BowdenCap_Open`. Snap both bowden caps into the front, with the open cap on the side your filament comes from.

<img src="../../assets/docs/DOPM/dopm_mainchamber_fastened.png" alt="Main chamber fastened" width="32%"> <img src="../../assets/docs/DOPM/mainchamber_carbonbasket_angle_300.png" alt="Basket inserted at angle" width="32%"> <img src="../../assets/docs/DOPM/mainchamber_sensor_out_fastened.png" alt="[300] Sensors on logo cap" width="32%">
<img src="../../assets/docs/DOPM/mainchamber_filters_inserted.png" alt="HEPA filters inserted" width="32%"> <img src="../../assets/docs/DOPM/mainchamber_hepa_cover_inserted.png" alt="HEPA cover" width="32%"> <img src="../../assets/docs/installation/s_sensor_holder.png" alt="[S] Sensor holder" width="26%">

> **Test now:** connect 12 V and check that the fan spins and all 4 sensors report (Klipper setup in section 11). Finding a loose plug is much easier before mounting.

---

## 10. Mounting

| Printer | Mount | Size |
| --- | --- | --- |
| Voron 2.4, Trident | **[BPM]** on the back panel cutout and top rear 2020 extrusion ([10A](#10a-back-panel-mount-bpm)) | **[S]** for 250 builds, **[300]** for 300/350 builds |
| Voron Switchwire | **[DOPM]** on the rear panel ([10C](#10c-voron-switchwire-dopm)) | **[S]** |
| Voron 0 | Does not fit: every V0.2 panel is 212 mm wide, smaller than even the **[S]** footprint (238 mm flow chamber, 249 mm lid). Use the [Nevermore Micro](https://github.com/nevermore3d/Nevermore_Micro) instead. | – |
| Other enclosed printers | **[DOPM]** on any panel with room for the footprint ([10B](#10b-direct-on-panel-mount-dopm)) | Whichever footprint fits the panel (see [1](#1-before-you-start)) |

### 10A. Back Panel Mount **[BPM]**

Video walkthrough: [FYSETC on YouTube](https://www.youtube.com/watch?v=hYod_lFw8lQ).

1. Take out the carbon basket. Taking off the lid also helps.
2. Thread **2× M3×25 SHCS** through the marked holes until the tips just poke out.
3. Align `0a.0_VoronExhaustFitting_BPM` in its grooves and fasten it with **7× M3×12 SHCS** **[300]**. **[S]** uses the S screw set from [2.2](#22-hardware). Then drive the M3×25 screws through.
4. Loosely thread **2× M3 T-nuts** onto the M3×25 tips.
5. Hang the unit on the top rear 2020 extrusion with the fitting through the panel cutout. Twist the T-nuts into the slot and tighten.
6. Fix `0a.1_BackPanelMount_BPM` with **4× M3×10 BHCS** + **2× M3×6 BHCS**.
7. Run one continuous PTFE tube through the PC4-M10 fitting and the slot in the back panel mount to the toolhead.
8. Close with `0a.2_BackPanelMountCover_BPM` and **2× M3×20 SHCS**.

<img src="../../assets/docs/BPM/bpm_mounting_exhaustfitting_fastened.JPEG" alt="Exhaust fitting fastened" width="32%"> <img src="../../assets/docs/BPM/bpm_mounting_stealthmax_mounting.JPEG" alt="Mounting on extrusion" width="32%"> <img src="../../assets/docs/BPM/bpm_mounting_backpanelmountcover_fastened.JPEG" alt="Cover fastened" width="32%">

### 10B. Direct On Panel Mount **[DOPM]**

Plan the position first. The exhaust blows hard, so keep it away from the bed center (near the front edge on a top panel is good). On a Voron 2.4 or any moving-gantry printer, use the top panel only, because the printed screws stick out 5 mm.

1. Tape the flow chamber to the panel. Use it as a drill guide and drill **8× 3 mm holes** at the circled spots: the 5 cross-piece centers plus the 3 small holes around the exhaust.
2. Remove the chamber. Cut **5× 40 mm holes** centered on the cross-piece holes, then cut the cross pieces out of the flow chamber.
3. From inside the printer, screw the 4× `0b.1_DirectOnPanelMountScrew_DOPM` through the intake holes into the flow chamber.
4. Fasten `0b.0_ChamberExhaustConnection_DOPM` over the exhaust hole from inside with **2× M3×25 SHCS** (M3×28 is better) + **1× M3×12 SHCS**. Add `0b.2_ExhaustPipe_DOPM` if you want it.

<img src="../../assets/docs/DOPM/dopm_3mm_hole_locations.png" alt="DOPM drill locations" width="45%"> <img src="../../assets/renders/dopm2.png" alt="DOPM mounted, from inside" width="50%">

### 10C. Voron Switchwire **[DOPM]**

Use the **rear panel** (360×426 mm). The top and side panels are only 270 mm deep, and the gantry frame runs across them, so neither size fits there. The **[S]** is recommended: it leaves about 55 mm of margin on each side and suits the smaller chamber. The **[300]** also fits, with about 30 mm per side. The Switchwire's 250×210 mm bed is too small to print either size's lid and main chamber, so print those parts on a bigger printer or buy a printed-parts kit.

<img src="../../assets/docs/installation/switchwire_rear_panel.png" alt="Switchwire rear panel placement" width="38%" align="right">

1. **Position:** centre the unit left to right and mount it as high as the panel brackets allow. This keeps it above the bed, which travels toward the rear panel at full Y.
2. **Orientation:** turn the flow chamber so the exhaust hole points up (12 o'clock). The exhaust then blows forward along the ceiling instead of onto the bed. If ABS or ASA prints warp, rotate the exhaust toward a side.
3. **Check before drilling:** hold the flow chamber against the inside of the panel. Make sure the footprint clears all brackets and clips, and that nothing comes within 5 mm of the panel at full Y travel or at maximum Z.
4. **Panel strength:** the panel carries the full filter weight (about 1.5 kg with carbon). Use an aluminium composite (ACM) or a stiff 3 mm panel. Thin acrylic can sag.
5. **Space behind the printer:** leave about 90 mm for the unit, plus room for the lid to swing open when you refill the carbon.
6. Drill and mount as in [10B](#10b-direct-on-panel-mount-dopm). Run the power cable down to the electronics bay under the deck.


---

## 11. Power-up and software

1. Fill the basket with carbon (**[300]** 2.0 L, **[S]** 1.4 L), then close the basket lid and the main lid.
2. Connect 12 V DC.
3. Finish the [Nevermore Controller setup](https://github.com/SanaaHamel/nevermore-controller#guide-setup):
    - Install the Klipper module.
    - Add the [minimal config](https://github.com/SanaaHamel/nevermore-controller#klipper-config-minimal).
    - Add the macros to your print start and end macros.
    - [Calibrate the VOC sensors](https://github.com/SanaaHamel/nevermore-controller/blob/main/doc/voc.adoc#baseline-calibration).
4. **Exhaust slider:** closed = recirculate and keep chamber heat (ABS/ASA). Open = slight negative pressure and a cooler chamber.

Questions? Ask on the [Nevermore Discord](https://discord.gg/H8tZ9fZVQ4).
