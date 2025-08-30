#!/bin/bash

#1(i) 
sed -n '/and/p' textfile
echo""

#1(ii)  
sed 's/language/lang/g' textfile
echo""
#1(iii)
sed '/is/d' textfile
echo""

#1(iv)
sed '=' textfile | sed 'N;s/\n//'
echo""

#1(v)
sed '1,2d' textfile
echo""

#1(vi)
sed -n 'p;n' textfile
echo""

#1(vii)
sed '0,/Python/s/Python/python/;0,/language/s/language/lang/' textfile
echo""
