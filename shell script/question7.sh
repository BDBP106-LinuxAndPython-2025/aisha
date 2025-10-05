#!/user/bin/bash

usage=$(df / | gawk 'NR==2 {print $5}' | sed 's/%//') #s/%// removes the % sign and compares the value

if [ "$usage" -gt 80 ]; then

	echo "Warning; The disc usage more than 80%"

fi
