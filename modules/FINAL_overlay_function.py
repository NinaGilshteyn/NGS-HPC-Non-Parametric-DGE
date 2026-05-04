# Author: Nina Gilshteyn, M.S.
# Affiliation: Deeds Lab, UCLA — Department of Integrative Biology & Physiology
# Status: Manuscript in preparation — "The Biology is in The Tails: Skewness and Upregulation in scRNA-seq Data"
#         Based on: Gilshteyn, N. (2024). The Biology is in The Tails: Skewness and Upregulation in scRNA-seq.
#         UCLA. ProQuest ID: Gilshteyn_ucla_0031N_23577. Merritt ID: ark:/13030/m5b96p3g.
#         Retrieved from https://escholarship.org/uc/item/8p46s4ck
# Profile: ninagilshteyn.github.io · github.com/NinaGilshteyn

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.ticker import LogLocator
import matplotlib.ticker as ticker

def gene_hist_overlay(group1_upregulated,group2_downregulated, group1_name, group2_name, dfname, log_y_axis,
tick_spacing_value, axis_thickness, tick_tickness, tick_length,
input_ymax, ymax, 
manual_xtick_switch,manual_xticks,
width_in_adobe, height_in_adobe):

    binz1 = int(len(group1_upregulated)**0.5)
    binz2 = int(len(group2_downregulated)**0.5)

    print('Generating Histogram') #subset the gene from each data 
    for col_name in group1_upregulated:   
        pre_col_data1 = group1_upregulated[col_name]
        pre_col_data2 = group2_downregulated[col_name]
        ############################################## Make with Ylog ###############################################################
        fig, ax = plt.subplots()

# Inclusive colorblind selection
## Converter to get hex codes from CMYK values : https://colordesigner.io/convert/cmyktohex
## CMYK Values: https://github.com/axismaps/colorbrewer/blob/master/cb.csv
## Source of GitBranch: https://cmap-docs.readthedocs.io/en/latest/catalog/qualitative/colorbrewer%3Aaccent_6/#hue-saturation
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         
        ax = sns.histplot(pre_col_data1,
             bins=binz1,
             color='#332288',
             edgecolor='#332288',
             linewidth=4,
             ax=ax)

        sns.histplot(pre_col_data2,
             bins=binz2,
             color='#88CCEE',
             edgecolor='#88CCEE',
             linewidth=4,
             ax=ax)



      

        if log_y_axis == 1:
            ax.set_yscale("log")
        else:
            print('Y axis on linear scale')

        ax.tick_params(direction="inout", width = tick_tickness, length = tick_length, which='both', labelsize=8)

        ############################################## AXES ################################################
        ax.spines['bottom'].set_linewidth(axis_thickness)
        ax.spines['left'].set_linewidth(axis_thickness)
        ax.spines['top'].set_visible(True)
        ax.spines['right'].set_visible(True)
        ax.spines['top'].set_linewidth(axis_thickness)
        ax.spines['right'].set_linewidth(axis_thickness)

        #################################################### X TICK MARKS #################################### 
        if manual_xtick_switch <0:
            print('auto generating x ticks')
        else:
            ax.set_xticks(manual_xticks)

        ################################################## Y TICK MARKS########################################


        if input_ymax > 0:
            # Set dynamic top limit with padding
            top = ymax * 1.2
            ax.set_ylim(0.4, top)
            # Automatically set ticks on log scale, base 10
            number_of_ticks = (np.log(ymax))+1   # 10 ^ number_of_ticks = ymax
            log_locator = ticker.LogLocator(base=10.0, subs=[1.0], numticks=number_of_ticks)
            ax.yaxis.set_major_locator(log_locator)
 
        elif input_ymax <0:
            print('y limit not provided by user. Auto-generating y-limit.') 
        elif input_ymax == 0:
            ax.set_yticks(manual_yticks)

        ################################################ Final touches on TICK MARKS and AXIS
        
        ax.set_xlabel('')
        ax.set_ylabel('') #remove labels to make adobe easier 
        ################################################ Fitting to adobe ###################

        AX_W_PT = width_in_adobe
        AX_H_PT = height_in_adobe
        # Padding for Margins around the axes (in points) to make room for labels/ticks/title
        # TUNE THESE to taste
        LEFT_PT   = 85    # room for y label + log tick labels
        RIGHT_PT  = 15
        BOTTOM_PT = 55    # room for x label + ticks
        TOP_PT    = 20    # room for title (set to 0 if no title)

        print('DEFAULT PT_PER_IN = 72')
        PT_PER_IN = 72
        FIG_W_IN = (LEFT_PT + AX_W_PT + RIGHT_PT) / PT_PER_IN
        FIG_H_IN = (BOTTOM_PT + AX_H_PT + TOP_PT) / PT_PER_IN
        fig.set_size_inches(FIG_W_IN, FIG_H_IN)
        left   = LEFT_PT / (FIG_W_IN * PT_PER_IN)
        bottom = BOTTOM_PT / (FIG_H_IN * PT_PER_IN)
        width  = AX_W_PT / (FIG_W_IN * PT_PER_IN)
        height = AX_H_PT / (FIG_H_IN * PT_PER_IN)
        ax.set_position([left, bottom, width, height])
        ax.tick_params(direction="in", width = tick_tickness, length = tick_length, which='both', labelsize=8)



        ################################################ saving file names


        med1 = np.median(pre_col_data1)
        med2 = np.median(pre_col_data2)

        dmed = np.abs(med1-med2)
  
        men1 = np.mean(pre_col_data1)
        men2 = np.mean(pre_col_data2)
        
        dmen = np.abs(men1-men2)

        metaweight = dmen - dmed

        recalc_stats = pd.DataFrame({'group1_name':f'{group1_name}', 'group2_name':f'{group2_name}','median1':med1,'median2':med2,'effectsize_median':dmed, 'mean1':men1, 'mean2':men2,'effectsize_mean':dmen, 'metaweight':metaweight},index=[0])
        recalc_stats.to_csv(f'metaweight_{metaweight}_pub_yloghist_{dfname}_{col_name}_stats.csv')
        #print('MINIMUM VALUE:', min_)
        print(ax.get_xticks())
        print(ax.get_yticks())
        plt.savefig(f'metaweight_{metaweight}_pub_yloghist_{dfname}_{col_name}.png')
        plt.savefig(f'metaweight_{metaweight}_pub_yloghist_{dfname}_{col_name}.eps', format = 'eps', dpi = 300)
        plt.close()  # Close the figure to free memory
        

