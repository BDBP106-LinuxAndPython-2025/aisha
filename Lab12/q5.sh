#!/bin/bash

function divide() {
	local x=$1
	local y=$2

	if [ "$y" == "0" ]; then
		echo "error:Division by zero"

		
	fi

	 quotient=$(echo "scale=2; $x / $y" | bc)

	local remainder=$[$x % $y]

	echo " quotient:" $quotient
	echo "remainder:" $remainder
}
divide "$1" "$2"
