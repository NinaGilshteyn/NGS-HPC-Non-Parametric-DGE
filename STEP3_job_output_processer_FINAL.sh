#!/bin/bash

awk 'FNR>1' simulated_stats*csv > pre_combined.csv
head -n 1 simulated_stats*200.csv > header.csv
cat header.csv pre_combined.csv > combined.csv
rm pre_combined.csv 
rm simulated_stats*csv
