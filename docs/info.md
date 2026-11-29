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

This STAR02 NOR4 candidate uses the 1×2 VAPWR template. The board supplies
1.800 V on VDPWR and 3.300 V on VAPWR. Verify the mask and board pin mapping
before connecting the sources. E FN erase and I HEI ADD are supervised
single-pulse experiments after startup and readback commissioning.
I FN erase is held. All three formal C8 dispositions remain held.

1. Start with the tile deselected, reset asserted, clock low, UI/UIO at
   `00/00` and R, H and STIM at zero. Enable with both global supplies
   stable. Keep reset asserted through rail settling and the R/H park
   ramp. The project enable operates the analogue switches and local
   power headers. The nominal cold-enable model stopped before the
   first read. Verify steady rails and both signed reads on the board.
2. For the room-temperature read study, loaded R and active STIM are near
   0.400 V. H parks at 0.400 V and reads at 1.000 V. Calibrate AOUT with
   a blank and current references of both signs. Read each cell separately
   and record both baselines before interpreting any change.
3. After both reads and a no-high sham are stable, use the timed sequence
   for one E FN erase or I HEI ADD shot. The H commands are 1.650 V and
   2.200 V respectively, each with **±50 µA source/sink compliance**.
   Follow the card's reset, discharge and readback order. The I HEI
   return tapers the final 20 mV of STIM over 80 µs, then waits 100 µs
   at ground before H park. Check both cells after the shot. Physical
   charge-transfer rate and repeated-use reliability remain open.

[STAR02 mask identity and experimental bench card](STAR02-BENCH.md)

### Test the receiver and network

First compare quiet `41/00`, `42/00` with direct drive `41/40`, `42/40`.
Read membrane and axon on separate shots. Then observe the receiver axon
with both sources off (`53/00`), E only (`57/40`), I only (`5B/40`) and
both on (`5F/40`). Try STIM from 0.400 V down to 0.153 V with a 7 µs
fall and 4 µs return. The exact STAR02 mask passed the 19 µs primer and
150 µs firing and inhibition comparison on the finite contact-board
model. The installed shuttle boundary remains a commissioning check.
Match the pulse, load and recovery time.
Establish repeatable E-only firing before scoring suppression. A quiet
receiver leaves source firing, weights, timing and receiver threshold
ambiguous.

## External hardware

Use a Tiny Tapeout demo board with an analogue mux, 1.800 V VDPWR, 3.300 V VAPWR and
a Kelvin VGND return. Use current-limited R and H supplies that can
sink current, a pulse generator and a signed STIM current meter. Buffer
AOUT before the cable. The modeled load is 100 MΩ in parallel with 19 pF at the board.
Use a dummy source to check the assembled input leakage, capacitance and
settling. At 0.200 V a 10 MΩ probe draws 20 nA, the nominal pull-up current.
