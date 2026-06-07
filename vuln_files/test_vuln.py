import os
import subprocess
import pickle

# Remote Code Execution (RCE) Vulnerabilities
user_input = "__import__('os').system('whoami')"
eval(user_input) 

# Command Injection
cmd = "ping -c 1 " + user_input
os.system(cmd)

# Insecure Deserialization
pickle.loads(b"cos\nsystem\n(S'whoami'\ntR.")
