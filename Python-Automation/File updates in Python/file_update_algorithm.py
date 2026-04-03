# File Update Algorithm in Python
# This script updates an IP allow list by removing addresses
# that are no longer authorized to access a restricted system.

import_file = "allow_list.txt"

remove_list = [
    "192.168.97.25",
    "192.168.158.170",
    "192.168.201.40",
    "192.168.58.57",
    "192.168.50.50",
]

# Open the file and read its contents
with open(import_file, "r") as file:
    ip_addresses = file.read()

# Convert the string of IP addresses into a list
ip_addresses = ip_addresses.split()

# Remove IP addresses that appear in the remove list
for element in ip_addresses[:]:
    if element in remove_list:
        print(f"Removing unauthorized IP: {element}")
        ip_addresses.remove(element)

# Convert the updated list back into a string
ip_addresses = "\n".join(ip_addresses)

# Write the revised allow list back to the file
with open(import_file, "w") as file:
    file.write(ip_addresses)

print("Allow list updated successfully.")