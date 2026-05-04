# Author: Nina Gilshteyn, M.S.
# Affiliation: Deeds Lab, UCLA — Department of Integrative Biology & Physiology
# Status: Manuscript in preparation — "The Biology is in The Tails: Skewness and Upregulation in scRNA-seq Data"
#         Based on: Gilshteyn, N. (2024). The Biology is in The Tails: Skewness and Upregulation in scRNA-seq.
#         UCLA. ProQuest ID: Gilshteyn_ucla_0031N_23577. Merritt ID: ark:/13030/m5b96p3g.
#         Retrieved from https://escholarship.org/uc/item/8p46s4ck
# Profile: ninagilshteyn.github.io · github.com/NinaGilshteyn

import pandas as pd
import numpy as np
from FINAL_overlay_function import gene_hist_overlay
from mod_2Gene_Comparison import pval




mtx1 = ''
mtx2 = ''
comparison_name = ''
GeneName = '' #this is to input into pval
amount_of_simulations = 50000
XTICKS_array = [1] # just put 1 because we are opting out of image since we are going cluster

######################################################################################################
df1 = pd.read_csv(mtx1, header = 0, index_col =0)
df2 = pd.read_csv(mtx2, header = 0, index_col =0)
print('count data from each condtion')
print(mtx1)
print(df1.head(3))
print(mtx2)
print(df2.head(3))

## enter here big box function that will output bootstrap plot in adobe size 

pval(df1[GeneName],df2[GeneName],cluster_switch =1, 
number_simulations = amount_of_simulations, dfname = comparison_name,
adobe_switch=-1,width=85.983,height=95.812,
manual_xtick_switch=-1,manual_xticks=XTICKS_array)

