#!/bin/bash

#2(i)
gawk '{if ($2<25) print $1}' textfile2
echo""

#2(ii)
gawk '{if ($3=="Physics") print $1}' textfile2
echo ""

#2(iii)
gawk '{print $1 "," $2 "," $3}' textfile2 > textfile2.csv
echo""
