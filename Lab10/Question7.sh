
#!/bin/bash
#Getting the username of the logged.in user

#logged_in_user=$(whoami)
#checking if the user is logged in
#if [ -n "loged_in_user" ];
#then
#	echo "The logged-in user is: $logged-in_USER"
#	else
#	echo "User is not logged in"
#	fi

#There are multiple error in this code. 1. Case insensitive.2. wrong variable name in the statement.3.wrong variablr name in the statement.


loggedinuser=$(whoami)
#checking if the user is logged in
if [ -n "loggedinuser" ];
then
	echo "The logged-in user is:" $loggedinuser
else
	echo "User is not logged in"
fi
