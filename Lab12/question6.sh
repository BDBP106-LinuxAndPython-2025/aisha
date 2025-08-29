#!/bin/bash

max() {
	local a=$1
	local b=$2
	if [ "$a" -gt "$b" ]; then
		echo "$a"
	else
		echo "$b"
	fi
}
read -p "enter a number: " num1
read -p "enter second number: " num2

maximum=$(max "$num1" "$num2")

echo "max is: $maximum"
