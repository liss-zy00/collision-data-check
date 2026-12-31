# Collision data check

**In the LAMDA file for ortho-H₂S, one energy level is wrong: level 16 (4₄₁) has the energy of level 8. The file for HCl has collision rates that jump by up to 10,000 times between neighbouring temperatures. The file for PO has one wrong level too, with a small effect.**

[LAMDA](https://home.strw.leidenuniv.nl/~moldata/) is the reference collection of collision data for radio astronomy. Programs such as RADEX use it to turn line brightness into
gas density and temperature. This project checks each file against itself.

## Findings

Seen on 30 and 31 December 2026.

**1. `oh2s.dat`: level 16 (4₄₁) is listed at 114.1776 cm⁻¹. It should be 195.6614 cm⁻¹.** The listed number is the energy of level 8 (4₁₄).

| Evidence | Energy of 4₄₁ (cm⁻¹) |
|---|---|
| Listed in the file | 114.1776 |
| From the file's own lines 16→6, 17→16 and 23→16 | 195.6614, all three |
| [JPL catalogue](https://spec.jpl.nasa.gov/), lower level of the line at 436.373 GHz | 195.6614 |

What it changes, in a simple optically thin model:

| Gas temperature (K) | Population of level 16 | Levels 1 to 5 |
|---|---|---|
| 30 | 50 times too high | less than 5 % |
| 100 | 3 times too high | less than 5 % |
| 300 | 1.4 times too high | less than 5 % |

So the 4₄₁–4₃₂ line at 650.374 GHz is the one most affected. Below about 50 K, other levels up to 15 can also be off by more than 50 % at some densities. The commonly observed low lines barely change.

The author of [pythonradex](https://github.com/gica3618/pythonradex) had already noted that these three lines do not match the level energies. We found no earlier statement of the cause or of the right value.

Copies of the same file are shipped with [Cloudy](https://gitlab.nublado.org/cloudy/cloudy) and [SpectralRadex](https://github.com/uclchem/SpectralRadex).

**2. `hcl.dat`: 51 collision rates jump by more than 10 times between neighbouring temperatures.** All of them start from J = 4 or 5. Example, 15→1 with para-H₂:

| T (K) | 10 | 20 | 30 | 50 | 80 | 100 | 200 | 300 |
|---|---|---|---|---|---|---|---|---|
| Rate (cm³/s) | 4.92e-13 | 4.73e-13 | 4.81e-13 | **1.71e-09** | **2.17e-09** | **2.42e-09** | 7.76e-13 | 7.82e-13 |

Real rates change smoothly. Hyperfine levels of the same J are very close in energy, so values of neighbouring levels were probably swapped at some temperatures.
We have not compared the file with the original paper (Lanza et al. 2014).

**3. `PO_hfs.dat`: level 104 is listed at 268.1694 cm⁻¹. It should be 268.7138 cm⁻¹.** The file's own lines 104→96, 106→104 and 108→104 all give 268.7138, which is also the energy of its twin, level 103. The listed decimals (.1694) are those of the next two levels, so it looks like a copying slip. The error is 0.54 cm⁻¹ (0.8 K), so it hardly changes any population. It matters for programs that compute line frequencies from the levels: these three come out 16 GHz off.

**The rest.** All 97 files linked on the site could be read and tested. Other jumps, listed in [`results/flags.csv`](results/flags.csv), are mostly extremely small rates or data scaled from older calculations. In `o++.dat`, the upper energy of line 4→3 is that of the line itself (28528.8 K, should be 29168.8 K).

> **Correction, 31 December 2026.** An earlier version of this page said that LAMDA has 77 files and that 75 could be read. Our first download was incomplete: 20 files were missing and two were cut.

## Find what you need

| You want | Go to |
|---|---|
| Effect of the H₂S error, by temperature and density | [`results/h2s_effect.csv`](results/h2s_effect.csv) |
| The 51 HCl rates | [`results/hcl_jumps.csv`](results/hcl_jumps.csv) |
| The largest flags in every file | [`results/flags.csv`](results/flags.csv) |

## Reproduce

```bash
bash code/download.sh        # all LAMDA files
python code/check.py         # consistency checks
python code/radex_mini.py    # effect of the H2S error
```

Python 3, numpy, pandas. Labels in `flags.csv` are in Portuguese: `freq` line frequency against levels, `Eu` upper energy, `sobe` rate given upwards, `pico` jump with temperature, `par repetido` repeated pair, `enorme` very large rate (normal for electrons).

## Limits

- Independent work, not peer reviewed. Not yet confirmed by LAMDA.
- The effect model has no line trapping, dust or shocks. It shows the size of the change, not a prediction for a real source.
- Errors that keep a file consistent with itself cannot be seen.

## Cite and reuse

See [CITATION.cff](CITATION.cff). Code under the [MIT licence](LICENSE). Please also cite LAMDA ([Schöier et al. 2005](https://doi.org/10.1051/0004-6361:20041729), [van der Tak et al. 2020](https://arxiv.org/abs/2004.11230)).
