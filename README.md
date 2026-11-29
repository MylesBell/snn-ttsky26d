# Analogue SNN Building Blocks

This chip lets you watch a neuron fire, measure what each kind of synapse
does on its own, and see how excitation and inhibition shape the response
of a connected network. The neural circuits run continuously without a
clock.

This local release candidate contains the four-pin STAR02 NOR4 layout. Mask selection and bench qualification are pending. [Candidate bench card](docs/STAR02-BENCH.md)

[Four analogue pins](#four-pins) · [Try the chip](#how-to-test) · [Datasheet](docs/info.md)

## How it works

The soma integrates incoming current on a membrane capacitor. When the
membrane voltage reaches threshold, the neuron sends a spike along its
axon. The soma then discharges the capacitor so the neuron can fire again.

[![A neuron charges, fires, resets and recovers.](media/soma-firing.gif)](media/soma-firing.gif)

[Still image](docs/soma-firing.png)

Each of the two source neurons connects to the receiver through a synapse.
A spike from the excitatory source adds current to the receiver. A spike
from the inhibitory source draws current away. Each synapse stores its
weight as charge on a floating gate. That weight sets how much current the
synapse contributes when a spike arrives.

[![The same stimulus reaches the receiver with excitation alone and with excitation and inhibition together.](media/follow-a-spike.gif)](media/follow-a-spike.gif)

[Still image](docs/follow-a-spike.png)

In the simulated network example, inhibition keeps the receiver quiet
with the same stimulus that makes it fire under excitation alone.

## Four pins

| Macro pin | Name | What it does |
| --- | --- | --- |
| `ua[0]` | R | 0.400 V supply for the neural circuit |
| `ua[1]` | H | Reference and programming input. Use 0.400 V at park and 1.000 V for readout. |
| `ua[2]` | AOUT | Analogue readout. Use a bench buffer before the cable. |
| `ua[3]` | STIM | Input for an external stimulus pulse |

Use the shuttle’s mux map to find the corresponding board connectors.
The board supplies 1.800 V on VDPWR and 3.300 V on VAPWR, referenced to VGND.
[Tiny Tapeout analogue pin guide](https://tinytapeout.com/specs/analog/#analog-pins)

## How to test

On the powered board, hold project reset low and set `UI/UIO` to `00/00`.
Enable the project with R, H and STIM at 0 V. This also connects its
analogue pins. Check the loaded rails and follow the candidate bench card for read selection and parking.
Calibrate AOUT with the measured STIM current difference between CAL on
and blank. The modeled AOUT load is 100 MΩ in parallel with 19 pF at the board.

1. **Soma.** Stimulate the receiving soma directly and watch the membrane
   voltage rise and reset.
2. **Soma and axon.** Repeat the stimulus with AOUT switched to the axon
   to see the outgoing spike.
3. **Excitatory synapse.** Read the standalone cell with STIM active
   and inactive before any write. Look for positive current.
4. **Inhibitory synapse.** Repeat for the standalone inhibitory cell.
   Look for negative current. Use both baselines and their blanks to track drift and neighbour disturbance.
5. **Connected network.** Compare both sources off, excitation alone,
   inhibition alone and both together. Establish repeatable receiver
   firing with excitation alone before testing suppression.

AOUT shows one signal at a time. The [datasheet bench steps](docs/info.md#how-to-test)
give the settings for each experiment.
