#!/usr/bin/env python3
"""Day 2 - Capstone Part 1
Convert an IP address from a string to an integer.
"""

# Hardcoded IP address from example
hardcoded_ip_address = "192.168.30.125"

# Convert IP address to an integer function
def convertIP2int(ipstring):
    octets = ipstring.split(".")

    ip_integer = (
        int(octets[0]) * (256 ** 3) +
        int(octets[1]) * (256 ** 2) +
        int(octets[2]) * 256 +
        int(octets[3])
    )

    return ip_integer

# Display the hardcoded integer value
print()
print("Example address from assignment")
print(f"Hardcoded IP Address: {hardcoded_ip_address}")
print(f"Integer Value: {convertIP2int(hardcoded_ip_address)}")
