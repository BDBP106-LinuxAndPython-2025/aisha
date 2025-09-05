#!/bin/bash
if [ $# -ne 4 ]; then
	echo "Error: 4 arguments needed."
	echo "$0 arg1 arg2 arg3 arg4."
fi
echo "argument1: $1"
echo "argument2: $2"
echo "argument3: $3"
echo "argument4: $4"


# ./q5.sh happy teachers day Mam
#argument1: happy
#argument2: teachers
#argument3: day
#argumenr4: mam

#$ ./q5.sh Good Day!
#Error: 4 arguments needed.
#./q5.sh arg1 arg2 arg3 arg4.
#argument1: Good
#argument2: Day!
#argument3:
#argument4:

