import pandas as pd 
from FINAL_overlay_function import gene_hist_overlay
from mod_2Gene_Comparison import pval



mtx1 = ''
mtx2 = ''
MARKERS = ['', '']
df1name = ''
df2name = ''
comparison_name = ''
YMAX = 
XTICKS_array = [] # just put 1 if 1st round and we don't know ticks yet

######################################################################################################
df1 = pd.read_csv(mtx1, header = 0, index_col =0)
df2 = pd.read_csv(mtx2, header = 0, index_col =0)
print('count data from each condtion')
print(mtx1)
print(df1.head(3))
print(mtx2)
print(df2.head(3))

df1 = df1[MARKERS]
df2 = df2[MARKERS]
################################## get histogram ###############################
gene_hist_overlay(group1_upregulated=df1,group2_downregulated=df2, group1_name=df1name, 
group2_name=df2name, dfname=comparison_name, log_y_axis =1,
tick_spacing_value=1, axis_thickness=2, tick_tickness=1, tick_length=10,
input_ymax=1, ymax=YMAX, 
manual_xtick_switch=1,manual_xticks=XTICKS_array, 
width_in_adobe = 148.9257, height_in_adobe=95.812)
################################### get stats ##################################
for i in MARKERS:
    a = df1[i]
    b = df2[i]
    order = pd.DataFrame(df1name + '-' + df2name)
    dMean = pd.DataFrame(np.mean(a) - np.mean(b))
    dMedian = pd.DataFrame(np.median(a) - np.median(b))
    metaweight = pd.DaraFrame(np.abs(dMean) - np.abs(dMedian))

    stats_output = pd.concat([order,dMean,dMedian,metaweight],axis=1)
    stats_output.columns = ['order', 'dMean', 'dMedian', 'metaweight']
    print(stats_output)
    stats_output.to_csv('observed_stats_gene_{i}.csv')


print('set parameters in FINAL_FIG5_new_run_this_BIGBOX.py before step 2')
