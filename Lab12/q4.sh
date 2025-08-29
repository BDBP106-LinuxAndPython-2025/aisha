#!/bin/bash

read -ra numbers < nums.text

for num in "${numbers[@]}";
do
        echo "original:" $num
        echo "double: $((num * 2))"
done

# < reads numbers from the file
# -a puts each number into array named numbers
# -r prevents backlash from being interpreted

