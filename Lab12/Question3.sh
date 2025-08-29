#!/bin/bash

echo -n "ENTER A NUMBER: "
read num
n=1
until [ $n -gt 15 ]
do
	echo "$num x $n = $(( num * n ))"
	((n++))
done

