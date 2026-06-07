#!/bin/bash

# Terminal Color codes
GREEN='\033[0;32m'
CYAN='\033[0;36m'
RED='\033[0;31m'
NC='\033[0;0m' # No Color

echo -e "${CYAN}[*] Initializing LangAudit Environment Setup Core...${NC}"

# Check if Python3 is installed
if ! command -v python3 &> /dev/null
then
    echo -e "${RED}[-] Critical Error: Python3 could not be found on this system${NC}"
    exit 1
fi

# Check if Pip is installed
if ! command -v pip3 &> /dev/null
then
    echo -e "${RED}[-] Critical Error: pip3 could not be found on this system${NC}"
    exit 1
fi

echo -e "${CYAN}[*] Installing structural package requirements...${NC}"
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo -e "\n${GREEN}[+] LangAudit environment deployment successful!${NC}"
    echo -e "${GREEN}[+] Run the tool using: ${CYAN}python3 LangAudit.py${NC}\n"
else
    echo -e "${RED}[-] Setup failed. Please check your network connection or permission flags${NC}"
    exit 1
fi