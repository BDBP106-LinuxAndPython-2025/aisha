#!/bin/bash

read -p "Enter a string;" str

if [ -z "$str" ]; then
	echo "String is empty"
else
	echo "String is not empty"
fi

if [ -n "$str" ]; then
	echo "String is not empty"
else 
	echo "String is empty"
fi


#-n = will give true if the string is not empty
#-z = will give true if it is not empty
