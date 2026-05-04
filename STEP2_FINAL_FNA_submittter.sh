#!/bin/bash

# Loop through all *df.csv files and submit a job for each
for i in {1..200}; do
  echo "Submitting job for $i"
  qsub -v VAR="$i" submit_FNA.sh  #this tells the computer to use the $i within the  submit_job.sh since I am not using it directly in shell
done


