# Data Filtering & Reference Compilation

## Contents
- `filter_georoc.py`: python script for filtering a data compilation downloaded from the GEOROC database
- `ref-finder_precomp-files.py`: python script to compile final list of data source references after filtering
- `GEOROC_all-settings_VOL_2025-09_Hf_all.csv`: GEOROC compilation; input file for `filter_georoc.py` 
- `GEOROC_all-settings_VOL_2025-09_Hf-ini_all.csv`: filtered dataset; output of `filter_georoc.py`
- `GEOROC_refs_final.csv`: list of DOIs and full references for the data sources of the filtered dataset; output of `ref-finder_precomp-files.py`

## Prerequisites & System Requirements
- python3
- pandas

This code was developed on macOS 15.6 using Python 3.13.5.

### Run times
- `filter_georoc.py`: ~2 seconds
- `ref-finder_precomp-files.py`: ~1 second


## Step 1: Data filtering & cleaning

### GEOROC compilation
Input file `GEOROC_all-settings_VOL_2025-09_Hf_all.csv` was generated from <https://georoc.eu/> (version 2025-12-01) using the following filter options:
- query by chemistry (abundances)
- HF176_HF177 > 0
- material: whole-rock (and volcanic glass)
- rock type: volcanic rock
- for all geological settings
- downloaded with all chemical variables, combined by 'OR', and all metadata



### Run filtering script
- Make sure the `infile` filename matches your CSV file from the previous step 
- execute, e.g. with `python3 filter_georoc.py` in a terminal
- Output: `GEOROC_all-settings_VOL_2025-09_Hf-ini_all.csv`

Functions performed by the filtering script:
- filter dataset to only include samples where an initial <sup>176</sup>$Hf/<sup>177</sup>Hf ratio was reported or that are younger than 10 Ma based on 'AGE (MIN.)' and the assigned 'GEOLOGICAL AGE'. 
- recalculate reported iron oxide values to FeOT for all samples 
- exclude samples with 'TECTONIC SETTING': ocean island, seamount, submarine ridge and convergent margin. 



## Step 2: Reference compilation

Input: 
- `GEOROC_all-settings_VOL_2025-09_Hf-ini_all.csv` (output from Step 1)
- `202?-??-4EZ7ID_CITATIONS.csv`: GEOROC compilation of all data references

Output: `GEOROC_refs_final.csv`


### Preparation
- Download latest list of references compiled in GEOROC from Precompiled Files > Sample Metadata

Here we used: 

DIGIS Team, 2024, "GEOROC Compilation: Sample Metadata", https://doi.org/10.25625/4EZ7ID, GRO.data, V10

Save `202?-??-4EZ7ID_CITATIONS.csv` in the same folder as the filtering script `ref-finder_precomp-files.py` and adjust file name in line 6, if necessary.

- If you change the name of the output data file from Step 1, adjust the input file name in line 9 of the filtering script.


### Run reference compilation script
e.g. in your terminal with
```
python3 ref-finder_precomp-files.py
```



### Conversion to bibtex (optional)

I use [doi2bib](https://pypi.org/project/doi2bib/) to generate a full bibtex reference file from the list of DOIs generated above.

```
doi2bib --input file_with_dois.txt --output refs.bib
```
