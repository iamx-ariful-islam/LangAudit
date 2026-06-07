require 'yaml'

# ❌ Dangerous Code Execution via Eval Matrix
user_input = "puts 'vulnerable'"
eval(user_input)

# ❌ System Command Injection
system("ping -c 1 #{user_input}")

# ❌ Insecure Deserialization via Untrusted YAML Load
YAML.load(user_input)
