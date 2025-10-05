#!/user/bin/bash

echo "Enter a number: "
read num

if ((num <=1 )); then
	echo "$num is not prime."
	exit
fi
is_prime=1

for (( i=2; i*i<= num; i++ )); do
	if (( num %i == 0 )); then
		echo "$num is not prime."
		is_prime=0
		break
	fi
done

if (( is_prime == 1 )); then
		echo "$num is prime."
		
fi


	



