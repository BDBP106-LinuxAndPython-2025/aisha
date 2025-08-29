#!/bin/bash

read -p "Enter directory name: " dir

if [ -d "$dir" ]; then
	echo "Directory exists. Listing files."
	ls "$dir"
else 
	echo "Directory does not exist.Creating directory"
	mkdir "$dir"
	echo "Directory created"
fi
