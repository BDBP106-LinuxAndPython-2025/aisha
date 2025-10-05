#!/user/bin/bash

echo "Enter a filename: "
echo "Enter a word: "
read file
read word



grep -H "$word" "$file"
echo""

