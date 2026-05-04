# Author: Nina Gilshteyn, M.S.
# Affiliation: Deeds Lab, UCLA — Department of Integrative Biology & Physiology
# Status: Manuscript in preparation — "The Biology is in The Tails: Skewness and Upregulation in scRNA-seq Data"
#         Based on: Gilshteyn, N. (2024). The Biology is in The Tails: Skewness and Upregulation in scRNA-seq.
#         UCLA. ProQuest ID: Gilshteyn_ucla_0031N_23577. Merritt ID: ark:/13030/m5b96p3g.
#         Retrieved from https://escholarship.org/uc/item/8p46s4ck
# Profile: ninagilshteyn.github.io · github.com/NinaGilshteyn

import pandas as pd
from mod_2Gene_Comparison import get_image_only



##########

total_amount_of_simulations_across_jobs = 10000000
file_with_observed_values = '' #should be from the overlay histogram stats output for the gene

###########
df = pd.read_csv('combined.csv', header = 0, index_col=0)

df = df['sim_metaweights']


############ import observed values and calc p-val
observe_val = pd.read_csv(file_with_observed_values, header = 0, index_col=0)

obs1 = float(observe_val['metaweight'])
print('Observed Value:', obs1)
int_obs1 = int(obs1)
############  Calc pval 

if int_obs1 >= 0:
    pval1 = (np.sum(df >= obs1) + np.sum(df<=-obs1)) / total_amount_of_simulations_across_jobs
    print('2-sided pvalue:', pval1) 
    pval1 = pd.DataFrame([pval1])
    print('pvaldf', pval1)
    pval1.columns=['two_sided_p_value']
    pval1.to_csv('two_sided_p_value.csv')
elif int_obs1 < 0:
    pval1 = (np.sum(df <= obs1) + np.sum(df>=-obs1)) / total_amount_of_simulations_across_jobs
    print('2-sided pvalue:', pval1) 
    pval1 = pd.DataFrame([pval1])
    pval1.columns=['two_sided_p_value']
    pval1.to_csv('two_sided_p_value.csv')

############ Get image 

get_image_only(x=df, manual_xtick_switch=-1, manual_xticks=1, 
numsim=total_amount_of_simulations_across_jobs, 
obs=obs1,width=85.983,height=95.812)


