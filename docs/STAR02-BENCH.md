# STAR02 four-pad bench handoff

Release GDS SHA-256 `8a1a87d02fa10f5f159e1ea7c1047f4e15a7f51e1762572083a51e9ff26b97a3`.
The [foundry width repair](FOUNDRY-WIDTH.md) has local physical checks.
Bench settings come from SKY130A foundry models at TT and 25 °C on
`d121a48b323d651fcc53f69d7ef533dcb0895cf1`, GDS
`adbb43a870ff832a3ac05ad6b66344fd2726addb348e27141f67c25429542290`.
The owner selects the submission. The bench scope is supervised single
pulses with both rails held on.

| Mode | Bench disposition |
| --- | --- |
| E FN erase | Experimental. The earlier matched dose and zero-transfer pair returns both signed reads. The alternate dwell dose and physical transfer remain open. |
| I HEI ADD | Experimental. The same-timing slow-tail triplet returns both reads. Commission the starting E read and the installed calibration. |
| I FN erase | Held. Keep this address and erase combination off. |

All three formal C8 dispositions remain held. Physical charge-transfer
rate, retention and repeated-use reliability require silicon evidence.

## Set up and commission

Confirm the fabricated revision and installed shuttle mux map before
connecting sources. Map `ua[0]` to R, `ua[1]` to H, `ua[2]` to AOUT and
`ua[3]` to STIM. The 1×2 wrapper uses common VGND, 1.8 V VDPWR and
3.3 V VAPWR. Use the analogue header on the stock demo board.

The RP2 can select the tile and hold static UI, UIO, clk and project reset.
The mux address reset and project `rst_n` are separate. Stop automatic
clocking. Use external timed source/sink drivers for the listed GPIO ramps
as needed. Set the corresponding RP2 pins to high impedance and verify the
actual transitions at the connector before a pulse.
[Tiny Tapeout demo board](https://github.com/TinyTapeout/tt-demo-pcb).

Use separate source/sink channels for R and H. Verify H foldback at −50
and +50 µA on a dummy load. Buffer AOUT at the board. The model uses
100 MΩ ∥ 19 pF at AOUT and 65 pF with 50 Ω series drive at STIM.
Measure the installed load, leakage, noise and settling. Use the same
load for each selected and blank reading.

1. Keep the tile deselected with both global supplies stable. Assert
   project reset, hold clk low and set UI/UIO to `00/00`. Hold R, H and
   STIM at 0 V. Leave AOUT in measurement mode.
2. Address the tile with mux ENA low and assert ENA once. Both on-chip
   headers and all four analogue switches follow selection. Hold reset
   and the zero forcings through the rail transition. Check global rail
   droop and record connector voltages and signed currents. The gated
   rails are internal to the macro.
3. With the tile selected, ramp R and H to about 0.400 V over 1 ms.
   Keep STIM at zero. Wait for the loaded park levels and currents to
   settle before releasing project reset. Confirm both signed AOUT
   baselines and an acceptable no-high sham before a programming shot.
4. If a rail droops, a force channel reaches compliance, or a stable
   signed reading is missing, return to powered park. Check the mux
   address, pad mapping, buffer load and ground return before trying
   another baseline.

The nominal cold-enable simulation timed out during the initial STIM
rise before either read. This leaves header settling and the first
paired read open for commissioning. The powered read and pulse results
below begin with the rails and pad feeds already established.

## Read and park at room temperature

For the first I read, keep clk low and request `00/02` at park. Bring H
to 1.000 V over 1 ms and bring STIM to about 0.400 V. Assert `04/02` and
wait at least 0.8 ms before `84/02`. Wait for AOUT to settle. The
retained powered model gives about 198.820 mV at the internal I drain.
Use settled AOUT and the installed calibration as observable checks.
After the I aperture, ground STIM. Bring H to 0.400 V over 1 ms before
releasing I. Keep VI and TIA on. Restore STIM, then H. Use separate
`84/00` same-load blanks before the `84/01` E read.

The previously powered model gives approximately +452 µV for I and
−1,248 µV for E. Establish these signs on the installed board. Interleave
each `84/00` blank at the same STIM and load. Verify both calibration
polarities using independent STIM-current observations before converting
AOUT differences to current. Fit the installed tile's gain and include
repeat blanks, residual settling and held-out residuals in the uncertainty.

## E erase discriminator

The reset-before-read, fixed-address sequence recovers both signed
reads in the modeled imposed-dose and zero-transfer arms. Use identical
timing for pulse and sham when commissioning. The alternate 100 µs STIM
dwell after the returned I read has completed sham and zero-transfer
controls. The exact-dwell imposed-dose read remains open. The two
controls differ by at most 0.37 µV on E and 0.30 µV on I.

1. Take the E and I starting baselines and interleaved blanks defined above.
   Ground STIM to disconnect read, bring H to 0.400 V, then remove E, VI
   and TIA. Keep UI/UIO at `00/00` and place STIM at 0.100 V for erase.
2. Set clock high to select the E address. After 1.75 ms, assert
   `00/20`. Hold 2 ms before moving H. Set H source and sink
   compliance to **±50 µA**. Ramp H from 0.400 to 1.650 V
   in 1 ms, hold 2.2 ms and ramp back to 0.400 V in 1 ms.
   H reached 1.64955 V at the tile and peak absolute H current was
   5.746 µA in the valid zero-transfer prefix. Log actual H and stop if
   foldback engages or loaded R, STIM or supply readback leaves the
   commissioned band.
3. Keep H at 0.400 V. Ground STIM during the discharge dwell and leave the
   E address high. Request `00/22` with a 20 µs I-request ramp through an
   active source/sink drive modeled as 50 Ω. This brings E erase to
   0.510 mV while the external erase pin is still high. With H and STIM
   parked, assert project reset. Bring the erase GPIO low over 100 µs
   with reset asserted. The resulting external word is `00/02`.
   Keep the address high. At 0.28 ms after the end of the erase ramp,
   drop I request over 20 µs and leave both read requests low.
   Start the 20 µs reset-release ramp 0.45 ms after the erase ramp.
   Verify both rails and parked H at each move.
4. Restore I-first read with the E address still high. Raise H to
   1.000 V after requesting I at 0.28 ms after reset release ends.
   Use a 20 µs I-request ramp with H and STIM parked. Restore STIM
   to 0.400 V, then assert VI and TIA at the
   reviewed 0.8 ms spacing. Take the I aperture. Ground STIM at
   48.805–48.825 ms. Park H at 48.825–49.825 ms,
   then drop I request at 50.15–50.17 ms. Restore STIM at
   50.23–50.53 ms and H at
   50.6–51.6 ms. Take the same-load `84/00` blanks and the
   `84/01` E aperture.
   Verify both signed readings. The imposed-dose arm returns I
   at +456.6 µV and E at −914.6 µV relative to the respective blanks.
   The initial values are +452.2 µV and −1,247.5 µV. The bounded model
   capture ends after the E aperture with E read still connected.
   For the alternate dwell, hold the ground command for 100 µs and
   confirm settled STIM within 50 µV of local ground. Park H at
   48.925–49.925 ms and use this variant for all comparison arms.
5. Use a matched sham with H kept at 0.400 V. The model comparison also
   uses a high-H zero-transfer arm and an imposed-charge arm. On silicon,
   measure repeatability and drift before interpreting a pulse response.
   Record pulse settings, both blank-referenced changes, supply and pad
   current traces and the applied uncertainty. Limit the assay to one supervised high pulse per comparison.

The verified capture starts with the tile selected and both rails on.
Use the following times relative to the start of that waveform. The I
blank follows the I read within each pair, after H and STIM park and
restoration. Each blank uses its own settled acquisition window.

| Event | Time in ms |
| --- | --- |
| Request pre-pulse I read, restore H and STIM, then assert VI and TIA | 9.10, 9.20–10.20, 10.25–10.40, 10.80 and 11.60 |
| Pre-pulse I read and I blank | 16.60–16.80 and 21.00–21.20 |
| Park STIM and H, then drop I request | 16.805–16.825, 16.825–17.825 and 18.15–18.17 |
| Restore STIM and H for pre-pulse blanks, then assert E | 18.23–18.53, 18.60–19.60 and 21.45 |
| Pre-pulse E blank and E read | 21.20–21.40 and 23.80–24.00 |
| Ground STIM, then park H after pre-pulse E read | 24.02–24.04 and 24.05–25.05 |
| Drop E, VI, then TIA with H parked | 25.35, 25.95 and 26.55 |
| Set STIM to 0.100 V, then assert E address | 28.00–28.15 and 28.75–28.77 |
| Assert erase GPIO | 30.50–30.52 |
| H ramp up, hold and ramp down | 32.50–33.50, 33.50–35.70 and 35.70–36.70 |
| Ground STIM during erase discharge | 37.00–38.00 |
| Interlock, assert reset, then drop erase GPIO | 39.92–39.94, 39.98–40.00 and 40.10–40.20 |
| Drop I request, release reset, then reassert I request | 40.48–40.50, 40.65–40.67 and 40.95–40.97 |
| Restore H and STIM, then assert VI and TIA | 41.20–42.20, 42.25–42.40, 42.80 and 43.60 |
| Returned I read and I blank | 48.60–48.80 and 53.00–53.20 |
| Returned E blank and E read | 53.20–53.40 and 55.80–56.00 |

## I HEI ADD discriminator

The exact-mask modeled pulse and returned reads use separate I and E
blanks. Commission the pre-program E reading separately and verify the
same read calibration before classifying a pulse. The matched recovery
compares E across the returned control and pulse arms.

1. Start with both rails stable, R and STIM near 0.400 V, H at 1.000 V
   and clock low. For the initial I read, assert `00/02`, `04/02` and
   `84/02` at 0.36, 1.16 and 1.96 ms on the powered fixture timeline.
   Take the I aperture at 4.40–4.60 ms. Ground STIM at 4.605–4.620 ms.
   Park H by 5.620 ms and release I, VI and TIA at 6.20, 7.00 and
   7.80 ms. Restore STIM to 0.400 V at 9.15–9.30 ms.
2. At parked H and settled STIM, drive `00/08` over 20 µs at 30.50 ms.
   Raise clock over 20 µs at 31.60 ms. Set H source and sink
   compliance to **±50 µA**. Ramp H from 0.400 to 2.200 V
   from 32.50 to 33.50 ms, hold until 35.70 ms and park by 36.70 ms.
   Hold H at 0.400 V for the no-high sham. Loaded H reaches 2.199 V.
   Peak model current is 16.94 µA. If H reaches compliance,
   ramp H back to park while selected and discard the comparison.
3. At parked H, drop clock at 37.20 ms and ground STIM over 1 ms
   starting at 37.40 ms. Assert project reset at 39.98–40.00 ms.
   Remove ADD at 40.10–40.20 ms. Confirm H parked and read and program
   controls low. Release reset at 40.65–40.67 ms before asserting
   the I read request at 40.95–40.97 ms.
4. Restore H to 1.000 V at 41.20–42.20 ms and STIM to 0.400 V at
   42.25–42.40 ms. Assert VI at 42.80 ms, then TIA at 43.60 ms.
   Read I at 48.60–48.80 ms. Ramp STIM to 20 mV at 48.824 ms,
   5 mV at 48.854 ms, 0.5 mV at 48.884 ms and ground at 48.904 ms.
   Hold STIM at ground for 100 µs. Park H from 49.004 to 50.004 ms
   and verify H and STIM settled before releasing I at 50.15 ms.
5. Restore STIM at 50.23–50.53 ms and H at 50.60–51.60 ms. Take
   same-load `84/00` blanks at 53.00–53.20 and 53.20–53.40 ms.
   Request `84/01` at 53.45 ms and read E at 55.80–56.00 ms.
   Keep both supplies on through the reads. Record the selected I
   change, E difference and blank uncertainty. The modeled imposed
   dose lowers I AOUT by 152.88–152.94 µV against both controls, with
   under 0.10 µV difference on E. The absolute E drift requires the
   commissioned pre-program aperture.

## Powered park and one fresh baseline

One exact-mask imposed-dose history completes the following powered park
and fresh pair. It reproduced the first E/I reads before changing any
bench command. Keep the E address high and both global supplies on.

- Ground STIM at 56.02–56.04 ms. Begin H park at 56.14 ms and reach
  0.400 V at 57.14 ms.
- Drive E request low over 20 µs beginning at 57.45 ms through the 50 Ω
  source/sink driver. Drop VI at 58.25 ms and TIA at 59.05 ms.
- Confirm both read requests low, H parked and STIM grounded by 59.25 ms.
  Repeat the I-first read commands starting at 60.10 ms, 19.15 ms
  after the first returned I request. Keep reset released, both supplies
  on and the E address fixed. Use the STIM dwell before parking H after
  I read. Take the fresh E aperture at 74.95–75.15 ms.

The fresh E and I readings match the first returned pair within 0.611
and 0.421 µV, respectively, in the foundry model. Keep the experiment to supervised single pulses. VI and TIA assertion repeat
thin-device terminal excursions that may degrade or disable the read
path over time. In the two-baseline history X315 peaks
at 2.062 V drain-to-source in eight episodes totaling 16.17 µs above
1.95 V. X756 peaks at 1.977 V across a gate terminal in four episodes
totaling 9.23 µs above 1.95 V. The separate millivolt-scale shuttle
body screen flags thick pMOS devices. Its worst sham excursion
is 1.361 mV at the R switch. Routine power cycling and repetitive
device lifetime remain unqualified.

All three formal C8 statuses are held. The HEI reset edge reaches
7.05 mV reference deviation for about 5.8 ns beyond 5 mV while H
is parked. The paired settled reads pass. Use supervised single
pulses while commissioning. I FN erase remains held.

For the experimental E-only network control, the exact GDS passes
with the Route03 finite board loads and preset network weights.
Set R to 0.400 V and H to 1.000 V. Use UI/UIO `57/40`. Drive STIM
from 0.399 V to 0.15341 V over
7 µs, hold for 19 µs and return over 4 µs. At 9 ms after the
primer starts, repeat with a 150 µs plateau. Expect no events on
the primer and one E and one receiver event on the longer shot.
After returning to equivalent rest, repeat with `5F/40` to
enable I. In the model both cells fire on the longer shot and the
receiver stays quiet. The actual shuttle network margin remains
a commissioning check.

## Stop and power recovery

For a planned stop, complete the discharge, park H, open read and assert
project reset. With the upstream rails still live and the project selected,
bring R, H and STIM to zero. Confirm the loaded endpoints before disabling
the mux. In the event of an unexpected loss, return the forcing channels
to zero, discard the interrupted pair, cold-start with the tile deselected
and reacquire both baselines. Neither independent-rail restart is qualified
on this GDS. The model of the earlier accidental core loss supports a
transient charge disturbance. Permanent damage and latch-up risk remain
undetermined. A supply interruption during high H is outside the evidence.
