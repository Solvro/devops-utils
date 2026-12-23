#!/usr/bin/env python3
# This script is part of the Solvro/devops-utils project, licensed under the MIT license:
# https://github.com/Solvro/devops-utils
#
# Copyright (C) 2026 Bartek21371

# Script for automatization process of adding new user on request to VPN with checking condition of that the user is not already added

#Modules
import subprocess
import sys
import pyperclip

#Paths
CONFIG_FILE="/home/bart/Documents/plik1test.txt"
ADD_NEW_USER_SCRIPT="/home/bart/Documents/testskrypt/new-vpn-user.sh"


#Normalize users from file and input user
PL_MAPPING = str.maketrans("ąęłóźżńść", "aelozznsc")
def normalize(text: str) -> str:
    return " ".join(text.lower().translate(PL_MAPPING).split())

#Input of user
user = input("Enter First Name and Last Name of user: ").strip()
if not user:
    print("ERROR: User name cannot be empty!")
    sys.exit(1)


# Normalize users and check is user already exist
with open(CONFIG_FILE, "r", encoding="utf-8") as f:
    existing_users={normalize(line.strip().lstrip("#")) for line in f if line.strip().startswith("#")}


if normalize(user) in existing_users:
    print(f"{user} is already exist.")
    sys.exit(0)

#Adding user if not exist
print(f"{user} does not exist, Running process of adding...")
add = subprocess.run([ADD_NEW_USER_SCRIPT,user], capture_output=True, text=True)

#Handling process of adding and copy output if process end running correctly
if add.returncode != 0:
    print(f"Script failed: code->{add.returncode} | \n{add.stderr.strip()}")
    sys.exit(add.returncode)

output = add.stdout.strip()
if output:
    pyperclip.copy(output)
    print("User added. Output for requesting user is copied to clipboard.")
else:
    print("User added. Output wasn't copied to clipboard!")
