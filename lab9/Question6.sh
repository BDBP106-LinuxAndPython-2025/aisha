#!/bin/bash

echo $HOME
bc << EOF
scale=5
23934/44343
EOF

ls $HOME/D*

grep "$USER" /etc/passwd
