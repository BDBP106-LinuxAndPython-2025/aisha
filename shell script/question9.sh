#!/user/bin/bash

numbers=(10 20 30 40)

echo "Numbers: ${numbers[@]}"

maximum=${numbers[0]}
minimum=${numbers[0]}

for num in "${numbers[@]}"
do
	if [ $num -gt $maximum ]; then
		maximum=$num
	fi
	if [ $num -lt $minimum ]; then
		minimum=$num
	fi
done

echo "maximum number: $maximum"
echo "minimum number: $minimum"

