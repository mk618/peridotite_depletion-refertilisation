# import python module(s)
import pandas as pd

##############################
# define file names
infile='GEOROC_all-settings_VOL_2025-09_Hf_all.csv'
outfile='GEOROC_all-settings_VOL_2025-09_Hf-ini_all.csv'

# define list of geological ages that are <10 Ma
geol_ages=['HOLOCENE','QUATERNARY','PLEISTOCENE','PLIOCENE','PLIOCENE-PLEISTOCENE','PLIOCENE-QUATERNARY']

# read input file
df_CIB = pd.read_csv(infile, encoding='iso-8859-1', low_memory=False, on_bad_lines='warn')

# remove string from headers: the compilation downloaded from includes alternative values measured for the same sample by a different method; only the first or "preferred" value is used here
df_CIB.columns = df_CIB.columns.str.replace(": altern. values or methods", "", regex=True)

# remove empty columns and non-data entries appended at the end of the data file (list of references, query details)
df_CIB.dropna(how='all', axis=1, inplace=True)
limit = df_CIB[df_CIB['Year'].str.contains('Download')].index
df_CIB = df_CIB.loc[:limit[0]-1]


# check total number of samples vs those that have HF176_HF177_INI reported
print(len(df_CIB), len(df_CIB['HF176_HF177_INI'].dropna()))

# assign HF176_HF177_INI values for samples that are younger than 10 Ma (but do not have HF176_HF177_INI assigned already)
# using the metadata field 'AGE (MIN.)'
df_CIB.loc[ (df_CIB['HF176_HF177_INI'].isnull() ) & ( df_CIB['AGE (MIN.)'].astype(float)<=1e7 ), ['HF176_HF177_INI']] = df_CIB['HF176_HF177']
# same for Nd, Sr and Pb isotope ratios
df_CIB.loc[ (df_CIB['ND143_ND144_INI'].isnull() ) & ( df_CIB['AGE (MIN.)'].astype(float)<=1e7 ), ['ND143_ND144_INI']] = df_CIB['ND143_ND144']
df_CIB.loc[ (df_CIB['SR87_SR86_INI'].isnull() ) & ( df_CIB['AGE (MIN.)'].astype(float)<=1e7 ), ['SR87_SR86_INI']] = df_CIB['SR87_SR86']
df_CIB.loc[ (df_CIB['PB206_PB204_INI'].isnull() ) & ( df_CIB['AGE (MIN.)'].astype(float)<=1e7 ), ['PB206_PB204_INI']] = df_CIB['PB206_PB204']
df_CIB.loc[ (df_CIB['PB207_PB204_INI'].isnull() ) & ( df_CIB['AGE (MIN.)'].astype(float)<=1e7 ), ['PB207_PB204_INI']] = df_CIB['PB207_PB204']
df_CIB.loc[ (df_CIB['PB208_PB204_INI'].isnull() ) & ( df_CIB['AGE (MIN.)'].astype(float)<=1e7 ), ['PB208_PB204_INI']] = df_CIB['PB208_PB204']

# repeat this step (assigning missing _INI values)
# using the metadata field 'GEOLOGICAL AGE' and the list of young geological periods defined above
df_CIB.loc[ (df_CIB['HF176_HF177_INI'].isnull() ) & (df_CIB['GEOLOGICAL AGE'].isin(geol_ages) ), ['HF176_HF177_INI']] = df_CIB['HF176_HF177']
df_CIB.loc[ (df_CIB['ND143_ND144_INI'].isnull() ) & (df_CIB['GEOLOGICAL AGE'].isin(geol_ages) ), ['ND143_ND144_INI']] = df_CIB['ND143_ND144']
df_CIB.loc[ (df_CIB['SR87_SR86_INI'].isnull() ) & (df_CIB['GEOLOGICAL AGE'].isin(geol_ages) ), ['SR87_SR86_INI']] = df_CIB['SR87_SR86']
df_CIB.loc[ (df_CIB['PB206_PB204_INI'].isnull() ) & (df_CIB['GEOLOGICAL AGE'].isin(geol_ages) ), ['PB206_PB204_INI']] = df_CIB['PB206_PB204']
df_CIB.loc[ (df_CIB['PB207_PB204_INI'].isnull() ) & (df_CIB['GEOLOGICAL AGE'].isin(geol_ages) ), ['PB207_PB204_INI']] = df_CIB['PB207_PB204']
df_CIB.loc[ (df_CIB['PB208_PB204_INI'].isnull() ) & (df_CIB['GEOLOGICAL AGE'].isin(geol_ages) ), ['PB208_PB204_INI']] = df_CIB['PB208_PB204']

# check number of accepted samples after assigning missing HF176_HF177_INI values
print(len(df_CIB['HF176_HF177_INI'].dropna()))

# remove any samples that still do not have HF176_HF177_INI and assign to new dataframe
df_CIB_Hf=df_CIB[df_CIB['HF176_HF177_INI'].notna()]

## recalculate all iron to FeOT where missing
# copy existing FEOT values into a new column
df_CIB_Hf['FEOT_calc(WT%)'] = df_CIB_Hf['FEOT(WT%)']
# where no FeOT exists, calculate it from FeO and Fe2O3
df_CIB_Hf.loc[df_CIB_Hf['FEOT_calc(WT%)'].isnull(), ['FEOT_calc(WT%)'] ] = df_CIB_Hf['FEO(WT%)'] + 0.8998*df_CIB_Hf['FE2O3(WT%)']
# for remaining missing FeOT values, calculate them from Fe2O3T
df_CIB_Hf.loc[df_CIB_Hf['FEOT_calc(WT%)'].isnull(), ['FEOT_calc(WT%)'] ] = 0.8998*df_CIB_Hf['FE2O3T(WT%)']


## remove any samples from oceanic or active margin settings
df_filtered = df_CIB_Hf[(df_CIB_Hf['TECTONIC SETTING']!='OCEAN ISLAND') & (df_CIB_Hf['TECTONIC SETTING']!='SEAMOUNT') & (df_CIB_Hf['TECTONIC SETTING']!='SUBMARINE RIDGE') & (df_CIB_Hf['TECTONIC SETTING']!='CONVERGENT MARGIN')]

# check final number of samples
print(len(df_filtered))

# save to output data file (name defined above)
df_filtered.to_csv(outfile, index=False)
