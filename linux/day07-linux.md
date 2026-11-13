# Day 7 – IP Addressing, Subnet Masks and CIDR

**Date:** November 9, 2026

**Goal:** Understand IPv4 addressing, public and private IP addresses, subnet masks, CIDR notation and subnet calculations. Learn to inspect network interfaces and routing information using Linux networking commands.

## 1. Linux Commands Learned Today

| Command | Purpose |
|---|---|
| `ip addr` | Display network interfaces and IP addresses |
| `ip -4 addr` | Display IPv4 addresses only |
| `ip -6 addr` | Display IPv6 addresses only |
| `ip addr show eth0` | Display details of a specific interface |
| `ip link` | Display network interfaces |
| `ip -s link` | Display interface statistics |
| `ip route` | Display the routing table |
| `ip route show default` | Display the default route |
| `ping hostname` | Test network reachability |
| `hostname -I` | Display assigned IP addresses |

## 2. IP Addressing Fundamentals

### What is an IP Address?

An IP address is a logical address assigned to a network interface to identify it on an IP network.

It allows devices to communicate with other devices across a network.

Example:

```text
192.168.1.10
```

This is an IPv4 address.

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

Used inside private networks such as home, office and cloud networks.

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

## 4. CIDR Notation

CIDR stands for Classless Inter-Domain Routing.

It represents an IP address and its network prefix using slash notation.

Example:

```text
192.168.1.10/24
```

Here:

- IP address: 192.168.1.10
- Network prefix: 24 bits
- Host bits: 8 bits
- Subnet mask: 255.255.255.0

### CIDR Host Calculation

Let:

- n = number of network bits
- h = number of host bits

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

The subtraction accounts for the network and broadcast addresses.

### Common CIDR Values

| CIDR | Subnet Mask | Total Addresses | Usable Hosts |
|---|---|---:|---:|
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |
| /29 | 255.255.255.248 | 8 | 6 |
| /30 | 255.255.255.252 | 4 | 2 |

Note: These usable-host calculations use traditional IPv4 subnet conventions. /31 and /32 have special uses.

## 5. Subnet Calculation

Subnetting divides a larger network into smaller logical networks.

Important terms:

- Network address: Identifies the subnet.
- Broadcast address: Identifies the subnet's broadcast destination.
- First usable address: First assignable host address in a traditional subnet.
- Last usable address: Last assignable host address in a traditional subnet.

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
192.168.1.100/27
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

100 belongs to the range 96–127.

Result:

| Item | Address |
|---|---|
| Network Address | 192.168.1.96 |
| First Usable Host | 192.168.1.97 |
| Last Usable Host | 192.168.1.126 |
| Broadcast Address | 192.168.1.127 |
| Usable Hosts | 30 |

### Important Subnetting Formula

Block size:

```text
256 - Subnet Mask Value in the Interesting Octet
```

The interesting octet is the octet where the subnet mask is neither 255 nor 0.

Example:

```text
/27 = 255.255.255.224

Block size = 256 - 224 = 32
```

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
default via 172.28.96.1 dev eth0
```

Here:

- `default`: Default route.
- `172.28.96.1`: Gateway address.
- `eth0`: Network interface used.

### Test Network Connectivity

```bash
ping google.com
```

Sends ICMP echo requests to test network reachability.

Stop continuous ping using:

```text
Ctrl + C
```

## 7. Practical Commands

### Inspect Network Configuration

```bash
ip addr
ip -4 addr
ip link
ip route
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

### Test Connectivity

```bash
ping -c 4 google.com
```

Sends four ping requests and displays the results.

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
15. `ip route` displays the routing table and default gateway.
16. `ping` tests network reachability using ICMP.

## 9. Practical Applications in DevOps

- IP addressing is essential for configuring servers and network interfaces.
- Subnetting is used to divide cloud networks into smaller networks.
- CIDR notation is commonly used in AWS VPC configuration.
- Subnet masks help determine whether IP addresses belong to the same subnet.
- Linux networking commands help troubleshoot connectivity problems.
- Routing tables determine how network traffic reaches its destination.

