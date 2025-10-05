#!/user/bin/bash

echo "current time for a minute:"
count=1
while [ $count -le 6 ]
do 
	date
	sleep 10
	count=$((count + 1))
done
