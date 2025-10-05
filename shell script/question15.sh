#!/user/bin/bash

date=$(date +%Y%m%d)
find . -type f -mtime +7 | tar -cvf files_old$date.tar.gz
