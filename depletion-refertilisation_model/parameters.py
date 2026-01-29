import numpy as np

# decay constants (lambdas)
lambda_Rb87=1.42e-11
lambda_La138=6.75e-12
lambda_Sm147=6.54e-12
lambda_Lu176=1.876e-11
lambda_U238=1.55125e-10
lambda_U235=9.8485e-10
lambda_Th232=4.9475e-11

# conversion factors(cf) for element ratios to PD (parent-daughter) isotope ratios 
cf_Rb87_Sr86=(87.62*0.2784)/(85.4678*0.0986)
cf_La138_Ce136=(0.0009*140.116)/(138.905*0.00185)
cf_Sm147_Nd144=(0.15*144.24)/(150.36*0.238)
cf_Lu176_Hf177=(0.0259*178.49)/(0.18606*174.967)
cf_U238_Pb204=(0.992745*207.2019)/(238.0289*0.0137)
cf_U235_Pb204=cf_U238_Pb204/137.82
cf_Th232_Pb204=(1*207.2019)/(0.0137*232.0381)


# define present-day minimum MORB values as present-day average depleted mantle, 
# Stracke et al., 2022, Ce from Willig et al., 2020 
IR_mantle_0_min_dict={'Sr87_Sr86_BSE_0':0.702140,'Ce138_Ce136_BSE_0':1.3364,\
                      'Nd143_Nd144_BSE_0':0.513385,'Hf176_Hf177_BSE_0':0.283500,\
                      'Pb206_Pb204_BSE_0':16.85,'Pb207_Pb204_BSE_0':15.30,'Pb208_Pb204_BSE_0':36.83}

# define present-day average MORB values
# Gale et al. 2013, Ce from Willig et al., 2020
IR_mantle_0_av_dict={'Sr87_Sr86_BSE_0':0.702864,'Ce138_Ce136_BSE_0':1.3367,\
                     'Nd143_Nd144_BSE_0':0.513073,'Hf176_Hf177_BSE_0':0.283160,\
                     'Pb206_Pb204_BSE_0':18.468,'Pb207_Pb204_BSE_0':15.511,'Pb208_Pb204_BSE_0':38.109}


################################################################################################
# ----- FUNCTIONS ---------

def fract_melt_res(F,D,source):
    '''
    Calculate trace element composition of residue after partial melting (accumulated fractional melting)

    input:
        F           float or numpy array of length X; (sequence of X number of) melt fraction(s)
        D           (23,)-numpy array; bulk partition coefficients for each of the trace elements in source 
        source      (23,)-numpy array; trace element composition of the source (before melting)
    output:
        residue     (23,X)-numpy array; trace element composition(s) of the residue after melting for each F
    '''

    ### test if F_lith is single melt fraction (float) or array of different melt fractions
    ### to create array of possible residue compositions
    if type(F) is float:
        residue = source * (1 - F)**(1/D - 1)
    else:
        res_i = np.array([source * (1 - x)**(1/D - 1) for x in F])
        residue = res_i.T 

    return residue



def compute_PDs(comp,cf_PD):
    '''
    Calculate isotope parent-daughter ratios from trace element composition

    input:
        comp        (23,X)-array containing trace element composition(s) to be used for PD ratio calculation
                    X can be 1 for single composition; or >1 for array of compositions
        cf_PD       (7,1)-array of conversion factors for trace element ratios to PD ratios; defined above
    output:
        PD_ratios   (7,X)-array of calculated isotope parent-daughter ratios
    '''

    # --- Set up default fudge dictionaries (all ones) if not provided ---
    elements = ['Cs','Rb','Ba','Th','U','Nb','Ta','La','Ce','Pb','Nd',
                'Sr','Zr','Hf','Sm','Eu','Ti','Gd','Dy','Y','Er','Yb','Lu']
    
    def default_fudge(user_dict):
        default = {el: 1.0 for el in elements}
        if user_dict is not None:
            default.update(user_dict)
        return default
      
    # --- Calculate parent-daughter ratios from trace element composition ---
    # The following ratios assume that the array positions correspond to specific elements:
    # For example, index 1 = Rb, index 11 = Sr, index 7 = La, index 8 = Ce, etc.
    Rb_Sr = comp[1] / comp[11]
    La_Ce = comp[7] / comp[8]
    Sm_Nd = comp[14] / comp[10]
    Lu_Hf = comp[22] / comp[13]
    U_Pb  = comp[4] / comp[9]
    Th_Pb = comp[3] / comp[9]
    TE_ratios = np.array([Rb_Sr, La_Ce, Sm_Nd, Lu_Hf, U_Pb, U_Pb, Th_Pb])

    
    # Scale to PD ratios using the correction factor (defined externally as cf_PD)
    # need to transpose TE_ratios before broadcasting if array of multiple compositions
    PD_ratios =  TE_ratios.T * cf_PD

    # transpose back, so that output has the same shape as input
    return PD_ratios.T



def compute_BSE(lambdas,factor_Ce,T=4.56e9,time_range_BSE=np.linspace(4.5e9,0,19)):
    '''
    Calculate BSE isotope evolution through Earth history 
    input:
        T                 float; age of the Earth in years (default 4.56e9)
        lambdas
        factor_Ce
    output:
        IR_BSE_0
        IR_BSE_t_final
        time_increments
    '''
    
    # input present-day BSE isotope ratios 
    # sources: (Ce: Willig & Stracke, 2020, Hf,Nd: Bouvier et al., 2008; Pb: Maltese & Mezger, 2020) 
    IR_BSE_0_dict={'Sr87_Sr86_BSE_0':0.7045,'Ce138_Ce136_BSE_0':1.336897,\
                   'Nd143_Nd144_BSE_0':0.512630,'Hf176_Hf177_BSE_0':0.282785,\
                   'Pb206_Pb204_BSE_0':18.05,'Pb207_Pb204_BSE_0':15.56,'Pb208_Pb204_BSE_0':38.18}
    
    IR_BSE_0=list(IR_BSE_0_dict.values())
    
    # input PD (parent-daughter) isotope ratios, sources as for isotope ratios 
    # for Rb-Sr calculate using BABI=0.698975, Hans et al. 2013
    BABI=0.698975
    PD_Rb87_Sr86_BSE_0=(IR_BSE_0[0]-BABI)/(np.exp(lambda_Rb87*T)-1)
    PD_La138_Ce136_BSE_0=0.1884
    PD_Sm147_Nd144_BSE_0=0.1960
    PD_Lu176_Hf177_BSE_0=0.0336
    PD_U238_Pb204_BSE_0=8.63
    PD_U235_Pb204_BSE_0=8.63/137.82
    PD_Th232_Pb204_BSE_0=34.8
    
    PD_BSE_0=np.array([PD_Rb87_Sr86_BSE_0, PD_La138_Ce136_BSE_0, PD_Sm147_Nd144_BSE_0, \
                       PD_Lu176_Hf177_BSE_0,PD_U238_Pb204_BSE_0, PD_U235_Pb204_BSE_0, PD_Th232_Pb204_BSE_0])
    
    # calculate BSE isotope ratios at 4.56Ga, but use Canyon Diabolo (CD) for Pb isotope ratios at 4.56Ga
    CD_values=np.array([9.307,10.294, 29.476])
    PD_BSE_0=PD_BSE_0*factor_Ce
    IR_BSE_T=IR_BSE_0-(PD_BSE_0*(np.exp(lambdas*T)-1))
    IR_BSE_T=IR_BSE_T[0:4]
    IR_BSE_T=np.hstack((IR_BSE_T,CD_values))
     
    IR_BSE_t=np.array([IR_BSE_0-(PD_BSE_0*(np.exp(lambdas*t)-1)) for t in time_range_BSE])
    IR_BSE_t_final=np.vstack((IR_BSE_T,IR_BSE_t))
    
    T_BSE=np.array([T])
    time_increments=np.hstack((T_BSE,time_range_BSE))

    return PD_BSE_0, IR_BSE_0, IR_BSE_t_final, time_increments
