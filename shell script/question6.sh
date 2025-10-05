#!/user/bin/bash

echo "Input a number: "
read num

for(( i=1; i<=20; i++ ))
do
	m=$((num * i))

	echo "$num * $i = $m"
done

