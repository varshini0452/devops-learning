# Day 8 – IP Addressing, Subnet Masks, CIDR and Subnet Calculations

**Date:** November 9, 2026

**GitHub upload date:** November 12, 2026

## Goal

- Understand IPv4 addressing and public/private IP addresses.
- Understand subnet masks and CIDR notation.
- Calculate network addresses, broadcast addresses and usable host ranges.
- Practise subnet calculations.
- Inspect network interfaces and routing information using Linux networking commands.

## 1. Linux Commands Learned Today

| Command | Purpose |
|---|---|
| `ip addr` | Displays all network interfaces and IP addresses |
| `ip -4 addr` | Displays IPv4 addresses only |
| `ip -6 addr` | Displays IPv6 addresses only |
| `ip addr show eth0` | Displays details of a specific interface |
| `ip link` | Displays network interface status |
| `ip -s link` | Displays network interface statistics |
| `ip route` | Displays the routing table |
| `ip route show default` | Displays the default route |
| `ping -c 4 google.com` | Tests network reachability using ICMP |
| `hostname -I` | Displays assigned IP addresses |
| `curl -I https://google.com` | Retrieves HTTP response headers |
| `ss -tuln` | Displays listening TCP and UDP ports |

## 2. IP Addressing Fundamentals

An IP address is a logical address assigned to a network interface to identify it on an IP network.

It allows devices to communicate with other devices across a network.

### IPv4 Address Structure

- IPv4 addresses contain 32 bits.
- They are divided into four groups called octets.
- Each octet contains 8 bits.
- Each octet has a decimal range of 0 to 255.

Example:

```text
192.168.1.10
```

Binary representation:

```text
11000000.10101000.00000001.00001010
```

Each octet represents 8 bits.

Total possible IPv4 addresses:

```text
2^32 = 4,294,967,296
```

### Public and Private IP Addresses

**Private IP addresses:**

Used inside private networks such as home, office and cloud networks. They are not directly routable across the public internet.

The three standard private IPv4 ranges are:

| Private IP Range | CIDR |
|---|---|
| 10.0.0.0 – 10.255.255.255 | 10.0.0.0/8 |
| 172.16.0.0 – 172.31.255.255 | 172.16.0.0/12 |
| 192.168.0.0 – 192.168.255.255 | 192.168.0.0/16 |

**Public IP addresses:**

- Globally routable IP addresses.
- Used for communication across the internet.
- Assigned through internet service providers or other authorized address allocation processes.

### NAT (Network Address Translation)

NAT allows devices using private IP addresses to communicate with external networks using translated addresses.

Example:

```text
Private IP: 192.168.1.10
       |
     Router
       |
   NAT Translation
       |
   Public IP
       |
    Internet
```

A router commonly performs NAT by translating private source addresses into a public address when devices access the internet.

## 3. Subnet Masks

A subnet mask identifies which bits of an IP address belong to the network portion and which belong to the host portion.

Example:

```text
IP Address:  192.168.1.10
Subnet Mask: 255.255.255.0
```

Binary representation:

```text
IP:
11000000.10101000.00000001.00001010

Mask:
11111111.11111111.11111111.00000000
```

- Binary `1` represents the network portion.
- Binary `0` represents the host portion.

In this example:

```text
Network portion: 192.168.1
Host portion:    10
```

There are 24 network bits and 8 host bits.

### Common Subnet Masks

| Subnet Mask | CIDR | Host Bits |
|---|---|---:|
| 255.0.0.0 | /8 | 24 |
| 255.255.0.0 | /16 | 16 |
| 255.255.255.0 | /24 | 8 |
| 255.255.255.128 | /25 | 7 |
| 255.255.255.192 | /26 | 6 |
| 255.255.255.224 | /27 | 5 |
| 255.255.255.240 | /28 | 4 |
| 255.255.255.248 | /29 | 3 |
| 255.255.255.252 | /30 | 2 |

### Binary to Decimal Conversion

Bit weights in an 8-bit octet:

```text
128 64 32 16 8 4 2 1
```

Example:

```text
11110000
```

Calculation:

```text
128 + 64 + 32 + 16 = 240
```

Therefore:

```text
11110000 = 240
```

Another example:

```text
11100000 = 128 + 64 + 32 = 224
```

## 4. CIDR Notation

CIDR stands for Classless Inter-Domain Routing.

It represents an IP address and its network prefix using slash notation.

Example:

```text
192.168.1.10/24
```

Here:

- IP address: `192.168.1.10`
- Network prefix: 24 bits
- Host bits: 8 bits
- Subnet mask: `255.255.255.0`

### CIDR Host Calculation

Let:

- `n` = number of network bits
- `h` = number of host bits

Host bits:

```text
h = 32 - n
```

Total IP addresses:

```text
2^h
```

Traditional usable host addresses:

```text
2^h - 2
```

The subtraction accounts for the network and broadcast addresses in ordinary IPv4 subnets.

### Common CIDR Values

| CIDR | Subnet Mask | Total Addresses | Traditional Usable Hosts |
|---|---|---:|---:|
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |
| /29 | 255.255.255.248 | 8 | 6 |
| /30 | 255.255.255.252 | 4 | 2 |

**Note:** These calculations use traditional IPv4 subnet conventions. `/31` and `/32` have special uses.

## 5. Subnet Calculation

Subnetting divides a larger network into smaller logical networks.

### Important Terms

- **Network address:** Identifies the subnet.
- **Broadcast address:** Identifies the subnet's broadcast destination.
- **First usable address:** First assignable host address in a traditional subnet.
- **Last usable address:** Last assignable host address in a traditional subnet.
- **Block size:** Number of addresses in each subnet range in the interesting octet.

Block size formula:

```text
Block size = 256 - subnet mask value
```

The interesting octet is the octet where the subnet mask is neither 255 nor 0.

### Example 1: /24 Subnet

Given:

```text
IP Address: 192.168.1.70/24
```

Subnet mask:

```text
255.255.255.0
```

Network address:

```text
192.168.1.0
```

Broadcast address:

```text
192.168.1.255
```

Usable host range:

```text
192.168.1.1 – 192.168.1.254
```

Usable hosts:

```text
2^8 - 2 = 254
```

### Example 2: /26 Subnet

Given:

```text
192.168.1.70/26
```

Subnet mask:

```text
255.255.255.192
```

Step 1: Calculate block size.

```text
256 - 192 = 64
```

Step 2: Identify subnet ranges.

```text
0 – 63
64 – 127
128 – 191
192 – 255
```

Step 3: Identify the range containing 70.

70 belongs to the range 64–127.

Therefore:

```text
Network Address:   192.168.1.64
First Usable Host: 192.168.1.65
Last Usable Host:  192.168.1.126
Broadcast Address: 192.168.1.127
```

Usable hosts:

```text
2^6 - 2 = 62
```

### Example 3: /27 Subnet

Given:

```text
192.168.1.150/27
```

Subnet mask:

```text
255.255.255.224
```

Block size:

```text
256 - 224 = 32
```

Subnet ranges:

```text
0 – 31
32 – 63
64 – 95
96 – 127
128 – 159
160 – 191
192 – 223
224 – 255
```

150 belongs to the range 128–159.

Result:

| Item | Address |
|---|---|
| Network Address | 192.168.1.128 |
| First Usable Host | 192.168.1.129 |
| Last Usable Host | 192.168.1.158 |
| Broadcast Address | 192.168.1.159 |
| Usable Hosts | 30 |

### Example 4: /28 Subnet

Given:

```text
10.0.0.50/28
```

Subnet mask:

```text
255.255.255.240
```

Block size:

```text
256 - 240 = 16
```

Subnet ranges:

```text
0 – 15
16 – 31
32 – 47
48 – 63
64 – 79
```

50 belongs to the range 48–63.

Therefore:

- Network address: `10.0.0.48`
- First usable host: `10.0.0.49`
- Last usable host: `10.0.0.62`
- Broadcast address: `10.0.0.63`
- Total addresses: 16
- Usable hosts: 14

## 6. Linux Network Inspection

Linux provides the `ip` command to inspect and manage network interfaces and routes.

### Display Network Interfaces

```bash
ip addr
```

Displays network interfaces, their states and assigned IP addresses.

### Display IPv4 Addresses

```bash
ip -4 addr
```

Displays IPv4 addresses only.

### Display IPv6 Addresses

```bash
ip -6 addr
```

Displays IPv6 addresses only.

### Display a Specific Interface

```bash
ip addr show eth0
```

Displays details of the `eth0` interface.

### Display Network Interface Statistics

```bash
ip -s link
```

Displays transmitted and received packet statistics.

### Display Routing Table

```bash
ip route
```

Displays the routing table, including the default gateway when configured.

Example:

```text
default via 172.19.96.1 dev eth0
172.19.96.0/20 dev eth0
```

Here:

- `default`: Default route.
- `172.19.96.1`: Gateway address.
- `172.19.96.0/20`: Network route.
- `eth0`: Network interface used.

### WSL Network Observations

Example observations from my WSL environment:

- `lo` is the loopback interface.
- `eth0` is the WSL virtual network interface.
- IPv4 address on `eth0`: `172.19.109.5/20`

The address `172.19.109.5/20` means:

- IP address: `172.19.109.5`
- Network prefix: `/20`
- Subnet mask: `255.255.240.0`
- Network address: `172.19.96.0`
- Broadcast address: `172.19.111.255`

The WSL gateway is part of its virtual networking environment and is not necessarily the physical Wi-Fi router.

## 7. Practical Commands

### Inspect Network Configuration

```bash
ip addr
ip -4 addr
ip -6 addr
ip link
ip -s link
```

### Identify Network Information

Record the following information from the output:

- Network interface names.
- IPv4 addresses.
- CIDR prefix lengths.
- Loopback address.
- Default gateway.
- Interface status.

### Check Routing Table

```bash
ip route
ip route show default
```

### Test Network Connectivity

```bash
ping -c 4 google.com
```

Sends four ICMP echo requests to test network reachability.

Stop a continuous ping using:

```text
Ctrl + C
```

### Test Connectivity Without DNS Lookup

```bash
ping -c 4 8.8.8.8
```

Tests connectivity to an IP address without requiring a DNS lookup for a hostname.

### Check Listening Ports

```bash
ss -tuln
```

Displays listening TCP and UDP sockets.

### Check HTTP Response

```bash
curl -I https://google.com
```

The `-I` option requests response headers without downloading the response body.

Common HTTP status codes:

| Status Code | Meaning |
|---|---|
| 200 | OK |
| 301 | Permanent redirect |
| 400 | Bad request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not found |
| 500 | Internal server error |
| 502 | Bad gateway |
| 503 | Service unavailable |

## 8. Key Learnings

1. IPv4 addresses contain 32 bits divided into four octets.
2. Each IPv4 octet has a decimal range of 0 to 255.
3. Private IP addresses are used inside private networks.
4. Public IP addresses are globally routable.
5. NAT translates addresses between network environments.
6. A subnet mask separates network bits from host bits.
7. CIDR represents the network prefix using slash notation.
8. Host bits = 32 - network prefix length.
9. Total addresses = 2^(number of host bits).
10. Traditional usable hosts = total addresses - 2.
11. Network and broadcast addresses are reserved in traditional IPv4 subnets.
12. Subnet block size = 256 - subnet mask value in the interesting octet.
13. Subnetting divides a larger network into smaller networks.
14. `ip addr` displays network interfaces and IP addresses.
15. `ip -s link` displays network interface statistics.
16. `ip route` displays the routing table and default gateway.
17. `ping` tests network reachability using ICMP.
18. `ss -tuln` displays listening TCP and UDP ports.
19. `curl -I` helps inspect HTTP response headers.

## 9. Practical Applications in DevOps

- IP addressing is essential for configuring servers and network interfaces.
- Subnetting is used to divide cloud networks into smaller networks.
- CIDR notation is commonly used in AWS VPC configuration.
- Subnet masks help determine whether IP addresses belong to the same subnet.
- NAT allows private-network devices to communicate with external networks.
- Linux networking commands help troubleshoot connectivity problems.
- Routing tables determine how network traffic reaches its destination.
- IP addressing and subnetting are important for Docker and Kubernetes networking.
- Listening-port inspection helps troubleshoot services and network access.
- HTTP response inspection helps diagnose web-server and application connectivity issues.
