# STAR02 foundry width repair

The mask widens two n-diffusion features in the digital decode and fills
the narrow interior of the HVI marker at the south guard. Magic also
extends the associated n-type implant at one diffusion neck. The GDS
comparison confirms that contacts, poly, metal and pads did not change.
This resolves the two supplemental
width checks reported in [issue #1](https://github.com/MylesBell/snn-ttsky26d/issues/1).

| Local check | Reviewed mask | Repaired mask |
| --- | ---: | ---: |
| HVI minimum width, 0.84 µm | 9 | 0 |
| Combined diffusion and tap minimum width, 0.17 µm | 3 | 0 |

The repaired mask also passed native and reimported Magic DRC, the six
local shuttle DRC decks, unique top-level LVS and the 54-port GDS/LEF
interface audit. Extraction found the same 768 device sites and unchanged
channel dimensions. Two decoder junctions have updated area or perimeter.
The largest change in a named wiring-capacitance term was 0.93 aF.
Electrical waveforms and device-stress findings in the bench card retain
their original mask.

The GDS workflow runs the two supplemental checks before publishing the
mask artifact. The local command below requires KLayout and a fresh
output directory.

```sh
python3 -B .github/scripts/foundry_width.py \
  gds/tt_um_mylesbell_snn.gds foundry-width
```
