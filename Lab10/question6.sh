#!/bin/bash
#echo "Input a number: "
#read n

#if [[ "$n" -gt 100 ); then
#	echo "The number is greater than 100."
#else
#	echo "The number is not greater than 100."
#fi
#if [[ "$n" -gt 100}] then 
	#echo "The number is greater than 100."
#fi

#there are error in this code. 1. Multiple use of bracket in if block. 2.syntax error, unexpected token } 3. unnecessary two if statemen:t.

echo "Input a number"
read n
if [ "$n" -gt 100 ]; then
	echo "The number is greater than 100"
else
	echo "The number is nit greater than 100"
fi

