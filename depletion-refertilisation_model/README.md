# Nd-Hf isotope modelling

## Contents
- `refertilised-lithosphere.ipynb`: Jupyter notebook containing the main code, including simple plots for visualisation
- `parameters.py`: parameters and functions called by the Jupyter notebook
- `input_compositions.csv`: table of mantle and melt trace element compositions, as well as partition coefficients
- `Stracke2022gc_OIB`: ocean island basalt compilation from Stracke et al. (2022), compiled from GEOROC. Data only used for comparison in plots.
- `apatite_melting.ipynb`: Jupyter notebook testing the Nd-Hf isotope contributions from melting an apatite-bearing lithospheric lithology

## Prerequisites & System Requirements

- Python3
- numpy
- pandas
- scipy
- matplotlib

This code was developed on macOS 15.6 using Python 3.13.5.

### Run times
- `refertilised-lithosphere.ipynb`: ~9 seconds
- `apatite_melting.ipynb`: <1 second

## Workflow

`refertilised-lithosphere.ipynb`

1. calculate trace element budget and isotopic composition of depleted continental mantle lithosphere (LM): melt depleted mantle by melt fraction, F, at time, t_LM
2. refertilise LM by reaction/equilibration with a small-fraction peridotite melt (variables: time of refertilisation, t_ref; LM and melt compositions, C; and degree of equilibration, R)
3. calculate isotope composition of refertilised LM after radiogenic ingrowth over time
4. form basalts by mixing melts from the asthenosphere and from refertilised LM


### Alternative: testing apatite-bearing source

`apatite_melting.ipynb`

1. Calculate Hf isotope composition of apatite and clinopyroxene after a maximum of 80 Ma residence time within the lithosphere
2. Melt this vein, calculate trace element composition of the melt and relative contributions from apatite and clinopyroxene
3. Based on the relative trace element contributions, calculate bulk isotopic composition of melt
4. If necessary, mix this melt with asthenospheric melt, so that final melt trace element composition matches observed sample from our dataset:
calculate required mixing proportion; then calculate isotopic composition of mixed melt



## References

Bouvier, A., Vervoort, J. D., & Patchett, P. J. (2008). The Lu–Hf and Sm–Nd isotopic composition of CHUR: Constraints from unequilibrated chondrites and implications for the bulk composition of terrestrial planets. Earth and Planetary Science Letters, 273(1–2), 48–57. https://doi.org/10.1016/j.epsl.2008.06.010  

DePaolo, D. J. (1981). Trace element and isotopic effects of combined wallrock assimilation and fractional crystallization. Earth and Planetary Science Letters, 53(2), 189–202. https://doi.org/10.1016/0012-821x(81)90153-9 

Gale, A., Dalton, C. A., Langmuir, C. H., Su, Y., & Schilling, J. (2013). The mean composition of ocean ridge basalts. Geochemistry, Geophysics, Geosystems, 14(3), 489–518. https://doi.org/10.1029/2012gc004334 

Hans, U., Kleine, T., & Bourdon, B. (2013). Rb–Sr chronology of volatile depletion in differentiated protoplanets: BABI, ADOR and ALL revisited. Earth and Planetary Science Letters, 374, 204–214. https://doi.org/10.1016/j.epsl.2013.05.029 

Kelemen, P. B., Dick, H. J. B., & Quick, J. E. (1992). Formation of harzburgite by pervasive melt/rock reaction in the upper mantle. Nature, 358(6388), 635–641. https://doi.org/10.1038/358635a0 

Klöcking, M., Hoggard, M. J., Rodríguez Tribaldos, V., Richards, F. D., Guimarães, A. R., Maclennan, J., & White, N. J. (2020). A tale of two domes: Neogene to recent volcanism and dynamic uplift of northeast Brazil and southwest Africa. Earth and Planetary Science Letters, 547, 116464. https://doi.org/10.1016/j.epsl.2020.116464 

Lu, J., Griffin, W. L., Tilhac, R., Xiong, Q., Zheng, J., & O’Reilly, S. Y. (2018). Tracking Deep Lithospheric Events with Garnet-Websterite Xenoliths from Southeastern Australia. Journal of Petrology, 59(5), 901–930. https://doi.org/10.1093/petrology/egy049 

Lu, J., Tilhac, R., Griffin, W. L., Zheng, J., Xiong, Q., Oliveira, B., & O’Reilly, S. Y. (2020). Lithospheric memory of subduction in mantle pyroxenite xenoliths from rift-related basalts. Earth and Planetary Science Letters, 544, 116365. https://doi.org/10.1016/j.epsl.2020.116365 

Maltese, A., & Mezger, K. (2020). The Pb isotope evolution of Bulk Silicate Earth: Constraints from its accretion and early differentiation history. Geochimica et Cosmochimica Acta, 271, 179–193. https://doi.org/10.1016/j.gca.2019.12.021 

McDonough, W. F., & Sun, S. -s. (1995). The composition of the Earth. Chemical Geology, 120(3–4), 223–253. https://doi.org/10.1016/0009-2541(94)00140-4 

Pilet, S., Baker, M. B., Müntener, O., & Stolper, E. M. (2011). Monte Carlo Simulations of Metasomatic Enrichment in the Lithosphere and Implications for the Source of Alkaline Basalts. Journal of Petrology, 52(7–8), 1415–1442. https://doi.org/10.1093/petrology/egr007

Sanfilippo, A., Stracke, A., Genske, F., Scarani, S., Cuffaro, M., Basch, V., Borghini, G., Brunelli, D., Ferrando, C., Peyve, A. A., & Ligi, M. (2024). Upwelling of melt-depleted mantle under Iceland. Nature Geoscience, 17(10), 1046–1052. https://doi.org/10.1038/s41561-024-01532-z 

Shaw, D. M. (1970). Trace element fractionation during anatexis. Geochimica et Cosmochimica Acta, 34(2), 237–243. https://doi.org/10.1016/0016-7037(70)90009-8 

Stracke, A., Snow, J. E., Hellebrand, E., von der Handt, A., Bourdon, B., Birbaum, K., & Günther, D. (2011). Abyssal peridotite Hf isotopes identify extreme mantle depletion. Earth and Planetary Science Letters, 308(3–4), 359–368. https://doi.org/10.1016/j.epsl.2011.06.012 

Stracke, A., Willig, M., Genske, F., Béguelin, P., & Todd, E. (2022). Chemical Geodynamics Insights From a Machine Learning Approach. Geochemistry, Geophysics, Geosystems, 23(10). https://doi.org/10.1029/2022gc010606 

Stracke, Andreas, & Bourdon, B. (2009). The importance of melt extraction for tracing mantle heterogeneity. Geochimica et Cosmochimica Acta, 73(1), 218–238. https://doi.org/10.1016/j.gca.2008.10.015 

Tilhac, R., Begg, G. C., O’Reilly, S. Y., & Griffin, W. L. (2022). A global review of Hf-Nd isotopes: New perspectives on the chicken-and-egg problem of ancient mantle signatures. Chemical Geology, 609, 121039. https://doi.org/10.1016/j.chemgeo.2022.121039 

Willig, M., Stracke, Andreas, Beier, C., & Salters, V. J. M. (2020). Constraints on mantle evolution from Ce-Nd-Hf isotope systematics. Geochimica et Cosmochimica Acta, 272, 36–53. https://doi.org/10.1016/j.gca.2019.12.029 


