#!/user/bin/bash

echo "Enter a textfile: "
read file

if [ -f "$file" ];then
	echo "File: $file"

	lines=$(wc -l < "$file")
	words=$(wc -w < "$file")
	characters=$(wc -m < "$file")

	echo "Number of lines: $lines"
	echo "Number of words: $words"
	echo "NUmber of characters: $characters"

else
	echo "File does not exist."
fi

