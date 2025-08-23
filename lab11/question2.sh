
#!/bin/bash

filename="$1"

if [ -e "$filename" ]; then
	echo "File exists"
else
	echo "File does not exist"
fi
if [ -s "$filename" ]; then
	echo "File exist and is not empty"
else
	echo "File exists and is empty"
fi
 
if [ -f "$filename" ]; then
	echo "It is a regular file"
else
	echo "It does not exist."
fi


#-e is to check if a file exist
#-s is to check if a file exist and is not empty
#-f checks if it is a regular file and if it exists
