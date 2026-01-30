import pandas as pd

##############################
## Download latest list of references compiled in GEOROC from Precompiled Files > Sample Metadata
## DIGIS Team, 2024, "GEOROC Compilation: Sample Metadata", https://doi.org/10.25625/4EZ7ID, GRO.data, V10
infile = '2024-12-4EZ7ID_CITATIONS.csv'


datafile = 'GEOROC_all-settings_VOL_2025-09_Hf-ini_all.csv'
outfile = 'GEOROC_refs_final.csv'


df = pd.read_csv(infile, header=0)                ### READ IN DATA: HEADER IN FIRST ROW

##############################################

### list of CITATION numbers in your filtered data sheet
#REF_NUMs = [10, 3698, 12000]
### OR read from your filtered data sheet ####
df_data_trim = pd.read_csv(datafile, header=0, low_memory=False)

### remove square brackets and citation text to get single column of CITATION numbers
df_data_clean = df_data_trim['CITATION'].str.split("]").str[0].str.replace("[", '', regex=True)

### drop duplicates and format as list of integers
REF_NUMs = df_data_clean.drop_duplicates().astype(int).to_list()


##############################################

### filter the Citations precompiled file by your list of CITATION numbers
### filtered dataframe will only contain references for your filtered data sheet
df_filtered = df[df['CITATIONS'].isin(REF_NUMs)]

### save to CSV
df_filtered.to_csv(outfile, index=False)

