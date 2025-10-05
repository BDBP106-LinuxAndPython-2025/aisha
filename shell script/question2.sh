#!/user/bin/bash

echo "Enter a filename: "
read n


if [ -f "$n" ]; then
        echo "$n file exists."
else
	 echo "$n does not exist."
fi 
        if [ -r "$n" ];then
                echo "$n is readable"
        else
                echo "$n is not readable."
        fi

 if [ -w "$n" ];then
                echo "$n is writable"
        else
                echo "$n is not writable."
		
 fi



