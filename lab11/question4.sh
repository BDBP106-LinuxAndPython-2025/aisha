#!/bin/bash

val1=Jayashree
val2=Nagesh
if [ $val1 \> $val2 ]; then
echo "$val1 is greater than $val2"
else
echo "$val1 is lesser than $val2"
fi

#when we use \ with >. only the comaprison of string is done but no file is created.
#with >, it is craeting and comapring.
