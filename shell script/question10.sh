#!/user/bin/bash

gawk -F, '{print $1, $3}' BrainCancer.csv
