
#!/bin/bash

echo "Input the file name"
read n
echo "The file:" $n

 
if [ -f "$n" ]; then
	echo "the file exists."
	if [ -x "$n" ];then
		echo "file is executable"
	else
		echo "file is not executable."
	fi
else
	echo "file does not exist."
f:i


