**To:** moldata@strw.leidenuniv.nl

**Subject:** LAMDA: wrong energy for level 16 in oh2s.dat, and irregular rates in hcl.dat

Dear LAMDA team,

In oh2s.dat, level 16 (4_4_1) is listed at 114.1776 cm-1, which is the energy of level 8 (4_1_4). It should be 195.6614 cm-1.

- The file's own lines 16-6 (3016.066 GHz), 17-16 (2040.913 GHz) and 23-16 (3028.389 GHz) all give 195.6614.
- The JPL catalog gives the same value.

With the listed energy, the population of this level is about 3 times too high at 100 K and 50 times at 30 K in a simple optically thin model. The low lines change by less than 5%. The author of pythonradex had already noted that these three frequencies do not match the level energies. Cloudy and SpectralRadex ship copies of the file.

In hcl.dat, 51 rates from the J = 4 and 5 levels jump by more than a factor of 10 between neighbouring temperatures. For example, 15-1 with para-H2 goes from 4.81e-13 at 30 K to 1.71e-09 at 50 K, then from 2.42e-09 at 100 K to 7.76e-13 at 200 K. Perhaps values of nearly degenerate hyperfine levels were swapped at some temperatures. I have not compared the file with Lanza et al. (2014).

The full list and the code are here: https://github.com/liss-zy00/collision-data-check

If these are already known, please ignore this message. Thank you for maintaining the database.

Best regards,
Lizzy
