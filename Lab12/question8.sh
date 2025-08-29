#!/bin/bash

#ls
#ls > listoffiles
#ls 1> listoffiles
#ls -l . newdir
#ls -l . newdir 1>presentfiles 2>filesnotpresent
ls -l . newdir >listoffiled

#since there is  1> and 2> in the last command the error shows up in the terminal and the successful output gets saved in listoffiles
#since there is 1> and 2> in the penultimate command ls  -l is successul and stored in presentfiles and new.dir is a error and saved in filesnotpresent 
