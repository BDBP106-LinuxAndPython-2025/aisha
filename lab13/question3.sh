#!/bin/bash

#3(i):
 gawk '$0 !~ /^>/' textfile3
#0 refers to the entire line.
#!~ means "does not match" the following pattern.
#/ ^>/ is the pattern that matches lines starting with >
echo""

#3(ii)
 sed 's/T/U/g' textfile3
echo""

#3(iii)
sed 's/^>seq1/human_gene/' textfile3
echo""
