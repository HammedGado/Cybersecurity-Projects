# Log File Parsing Script
# This script reads a security log, appends a missing entry,
# and creates an allow list file.

# File names
log_file = "login.txt"
allow_file = "allow_list.txt"

# Missing log entry
missing_entry = "jrafael,192.168.243.140,4:56:27,2022-05-09"

# Step 1: Read log file
with open(log_file, "r") as file:
    text = file.read()

print("Original Log File:\n", text)

# Step 2: Append missing entry
with open(log_file, "a") as file:
    file.write("\n" + missing_entry)

# Step 3: Read updated file
with open(log_file, "r") as file:
    updated_text = file.read()

print("\nUpdated Log File:\n", updated_text)

# Step 4: Create allow list
ip_addresses = "192.168.218.160 192.168.97.225 192.168.145.158 192.168.108.13"

with open(allow_file, "w") as file:
    file.write(ip_addresses)

# Step 5: Read allow list
with open(allow_file, "r") as file:
    allow_text = file.read()

print("\nAllow List:\n", allow_text)