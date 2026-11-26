## How it works

You can drive the receiving soma directly and watch its membrane charge
and reset. Switch AOUT to the axon and repeat the stimulus to see the
outgoing spike.

![Simulation of a neuron charging, firing and resetting.](soma-firing.png)

Two source neurons feed the receiver. One synapse adds current and the
other draws it away. Floating-gate charge sets each synapse's strength.

Two standalone cells let you read the excitatory and inhibitory currents
separately and apply programming pulses from H.

![Simulation showing how the same pulse affects the receiver with excitation alone and with inhibition added.](follow-a-spike.png)

## How to test

Use the shuttle’s mux map to find these four pins on the board.

| Macro pin | Name | What it does |
| --- | --- | --- |
| `ua[0]` | R | 0.400 V neural supply |
| `ua[1]` | H | Reference and programming input |
| `ua[2]` | AOUT | Buffered analogue output |
| `ua[3]` | STIM | Stimulus input |

Use hex `UI/UIO` words. Connect ground and select the mux with VDPWR,
R, H and STIM at zero. Hold `clk`, `ena` and `rst_n` low. Preset `00/00`.
Keep the leads connected. Start the VDPWR ramp, then bring R to 0.400 V,
H to 0.420 V and STIM to 0.400 V during the ramp.

Check loaded voltages and supply currents. Release reset, then enable at
`00/00`. For reads, raise H to 1.000 V. Between modes, park STIM at
0.400 V and use `00/00` to open AOUT and turn off delivery. Let each
selection settle.

### Read both standalone cells before programming

Keep the programming bits low. Use `48/00` to calibrate the STIM
observer at 190 and 210 mV. Check an intermediate point. To calibrate
current, pair `A4/00` (CAL on) with `84/00` (blank) at the same measured
STIM connector voltage. Fit the AOUT change against the measured STIM
connector current change, CAL on minus blank. Count current into STIM
as positive. Use points above and below the sense voltage and verify
separate held-out points of both signs. Use `64/00` to observe the sense
voltage with CAL on. Repeat blanks to check drift.

| Cell | Current word | Drain check |
| --- | --- | --- |
| Excitatory (E) | `84/01` | `44/01` |
| Inhibitory (I) | `84/02` | `44/02` |

Read each cell at STIM = 0.400 V (active) and 0 V (inactive). Subtract
a settled `84/00` blank at each matching STIM voltage. Divide the AOUT
change by the signed gain. Expect positive E current and negative I
current when the cells respond. Check selected drains at 195–205 mV,
matched within 0.500 mV for comparisons. An initially blank cell only
bounds current at the tested bias. Its starting charge and access path
are still unknown.

### Test a powered I write

Start with matched, repeatable E and I reads. Keep power on and return H to
0.420 V at `00/00`. Select I ADD with `00/08`. Ramp H to 1.750 V in
1 ms, hold for 2.2 ms and ramp back in 1 ms. Hold `00/08` for another
2.2 ms to discharge, then release to `00/00`. In the matched sham, use
the same timing with H held at 0.420 V. Return H to the read level.
Read both cells as soon as settled and again after a declared powered
dwell. Record each delay from the end of the plateau or its sham equivalent.
Compare changes against sham and use untouched E to check for disturb.
A null bounds the change still present at the read. Leave E ADD and
shared erase off.

### Test the receiver and network

First compare quiet `41/00`, `42/00` with direct drive `41/40`, `42/40`.
Read membrane and axon on separate shots. Then observe the receiver axon
with both sources off (`53/00`), E only (`57/40`), I only (`5B/40`) and
both on (`5F/40`). Try STIM from 0.400 V down to 0.153 V with a 7 µs
fall, 30 µs hold and 4 µs return. Match the pulse, load and recovery time.
Establish repeatable E-only firing before scoring suppression. A quiet
receiver leaves source firing, weights, timing and receiver threshold
ambiguous.

## External hardware

Use a Tiny Tapeout demo board with an analogue mux, 1.800 V VDPWR and
a Kelvin VGND return. Use current-limited R and H supplies that can
sink current, a pulse generator and a signed STIM current meter. Buffer
AOUT before the cable. The modeled load is 100 MΩ in parallel with 24 pF.
Use a dummy source to check the assembled input leakage, capacitance and
settling. At 0.200 V a 10 MΩ probe draws 20 nA, the nominal pull-up current.
