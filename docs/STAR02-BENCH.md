# STAR02 four-pad bench review

GDS `adbb43a870ff832a3ac05ad6b66344fd2726addb348e27141f67c25429542290`.
Engineering review only. Final submission and silicon bench approval are pending. Its settings are from
SKY130A foundry-model evidence at TT and 25 °C.

## Set up and commission

Map `ua[0..3]` to R, H, AOUT and STIM using the installed shuttle mux map.
Sense the rail and connector voltages at the breakout against VGND. Use
separate source/sink channels for R and H. Verify H foldback at −50 and
+50 µA on a dummy load before connecting the tile. Aim for a buffered
100 MΩ ∥ 19 pF AOUT load to board return near the 0.2 V read operating point.
The model includes 65 pF at the STIM port and 50 Ω of series drive.
Record installed input leakage, capacitance, noise and settling. The
calibration and paired assay need the same wiring and load.

The local 1.8 V and 3.3 V headers and four analogue switches follow project
selection. Use the stock board to select the tile with the global rails
stable. Independent rail ramps require a separately commissioned breakout.
The timed ramps below assume an external source/sink drive on the affected
GPIOs, with the board controller disabled on those lines. Record the
actual crossing times and rail droop during commissioning.
Begin commissioning with the project deselected, project reset asserted,
clock low, UI/UIO `00/00` and external forcing channels at zero. Log
connector voltages and signed currents during first enable. The exact
electrical experiment below begins with both rails and the pad feeds
already powered. Treat power-up and mux-deselect behavior as commissioning
measurements.

## Read and park at room temperature

Set loaded R and active STIM near 0.400 V and set nominal read H to 1.000 V.
For the first I read, use clock low and assert `00/02`, then `04/02`, then
`84/02`, with 0.8 ms between commands. Wait for AOUT to settle. The
exact-mask first I drain was 198.820 mV. Ground STIM after the read and
bring H to 0.400 V over 1 ms. Release I, VI, then TIA at 0.8 ms spacing.
Keep H at its park level while restoring STIM after the release. Use
`84/00` for a same-load blank and `84/01` for the E read with VI and TIA
already on. Blank-referenced AOUT in the paired model history was
approximately +452 µV for I and −1,248 µV for E. Establish these signs and
record repeatable baselines from the installed board.

Interleave each `84/00` blank at the same actual STIM and AOUT load.
Validate both calibration polarities with independent STIM-current
observations before converting AOUT differences to current. Treat the
original STAR02 gain as a calibration reference. Its GDS differs from this
package. Fit the gain on the installed tile and include repeat blanks and
held-out residuals in the uncertainty bound.

## E erase discriminator

The imposed-dose and matched zero-transfer simulations both reached the
returned reads with the reset-before-read sequence. At AOUT the difference
was +321.468 to +322.104 µV on E and −0.283 to +0.285 µV on I. These
are simulated responses to imposed charge.

In the separate no-high sham (run 334), STIM reached ground before H
started returning to park. Both blank-referenced reads completed. The
change from baseline was +10.90 to +11.23 µV on E and +4.22 to +4.51 µV
on I. This run passed the H current limit and the E repeatability check.
The shuttle-body and whole-tile stress checks failed. The capture ends
before the final E read disconnect.

1. Take the E and I starting baselines and interleaved blanks defined above.
   Ground STIM to disconnect read, bring H to 0.400 V, then remove E, VI
   and TIA. Keep UI/UIO at `00/00` and place STIM at 0.100 V for erase.
2. Set clock high to select the E address. After 1.75 ms, assert
   `00/20`. Hold 2 ms before moving H. Set H source/sink compliance to **±50 µA**. Ramp H from 0.400 to 1.650 V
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
   48.805–48.825 ms. Park H at 48.825–49.825 ms, then drop I request
   at 50.15–50.17 ms. Restore STIM at 50.23–50.53 ms and H at
   50.6–51.6 ms. Take the same-load `84/00` blanks and the
   `84/01` E aperture.
   Verify both signed readings. The imposed-dose arm returns I
   at +456.6 µV and E at −914.6 µV relative to the respective blanks.
   The initial values are +452.2 µV and −1,247.5 µV. The bounded model
   capture ends after the E aperture with E read still connected.
5. Use a matched sham with H kept at 0.400 V. The model comparison also
   uses a high-H zero-transfer arm and an imposed-charge arm. On silicon,
   measure repeatability and drift before interpreting a pulse response.
   Record pulse settings, both blank-referenced changes, supply and pad
   current traces and the applied uncertainty. Commission single pulses
   before attempting accumulation.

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

All three formal C8 statuses are held. The bounded E experiment includes
terminal stress exceptions and an unqualified final E read disconnect and
park. I FN and I HEI lack complete same-mask paired pulse and return
evidence. Retain the originally demonstrated 150 µs network sequence as a
starting point for commissioning. Its passing driven controls used the
original STAR02 direct-contact boundary.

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
