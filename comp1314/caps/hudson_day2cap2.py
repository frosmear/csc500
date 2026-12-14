#!/usr/bin/env python3
"""Day 2 - Capstone Part 2
Convert IP addresses to integers and calculate network addresses.
"""

# Hardcoded IP address from example
hardcoded_ip_address = "192.168.30.125"
hardcoded_cidr = 24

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

# Convert integer to IP address string
def convertInt2IP(ip_integer):
    octet1 = ip_integer // (256 ** 3)
    octet2 = (ip_integer % (256 ** 3)) // (256 ** 2)
    octet3 = (ip_integer % (256 ** 2)) // 256
    octet4 = ip_integer % 256

    return f"{octet1}.{octet2}.{octet3}.{octet4}"

# Calculate network ID, first, last, and broadcast addresses
def calculateNetwork(ip_integer, cidr):
    host_bits = 32 - cidr
    host_mask = (1 << host_bits) - 1
    network_mask = (0xFFFFFFFF << host_bits) & 0xFFFFFFFF

    network_id = ip_integer & network_mask
    broadcast = network_id | host_mask
    first = network_id + 1
    last = broadcast - 1

    return network_id, first, last, broadcast

# Display IP address and network information
def printIPInfo(ip_address, cidr):
    ip_integer = convertIP2int(ip_address)

    network_id, first, last, broadcast = calculateNetwork(
        ip_integer, cidr
    )

    print()
    print(f"IP Address:       {ip_address}/{cidr}")
    print(f"Integer Value:    {ip_integer} ({ip_address})")
    print(f"Network ID:       {network_id} ({convertInt2IP(network_id)})")
    print(f"First Address:    {first} ({convertInt2IP(first)})")
    print(f"Last Address:     {last} ({convertInt2IP(last)})")
    print(f"Broadcast:        {broadcast} ({convertInt2IP(broadcast)})")

# Main program
def main():
    print()
    print("Example address from assignment")
    printIPInfo(hardcoded_ip_address, hardcoded_cidr)

    # I like whitespace before the Linux prompt
    print()

if __name__ == "__main__":
    main()
