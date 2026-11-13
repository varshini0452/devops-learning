# Day 8 – IP Addressing, Subnet Masks, CIDR and Subnet Calculations

**Date:** November 9, 2026

**GitHub upload date:** November 12, 2026

## Goal

- Understand IPv4 addressing and private/public IP addresses.
- Understand subnet masks and CIDR notation.
- Calculate network addresses, broadcast addresses and usable host ranges.
- Practise subnet calculations.
- Inspect network interfaces and routing information using Linux commands.

## 1. Linux Commands Learned Today

| Command | Purpose |
|---|---|
| `ip addr` | Displays all network interfaces and IP addresses |
| `ip -4 addr` | Displays IPv4 addresses only |
| `ip -6 addr` | Displays IPv6 addresses only |
| `ip addr show eth0` | Displays details of the eth0 interface |
| `ip link` | Displays network interface status |
| `ip -s link` | Displays network interface statistics |
| `ip route` | Displays the routing table |
| `ip route show default` | Displays the default route |
| `ping -c 4 google.com` | Tests network reachability using ICMP |
| `hostname -I` | Displays assigned IP addresses |
| `curl -I https://google.com` | Retrieves HTTP response headers |
| `ss -tuln` | Displays listening TCP and UDP ports |

## 2. IP Addressing Fundamentals

An IP address identifies a device or network interface on an IP network.

### IPv4 Address

- IPv4 uses 32 bits.
- It is divided into four octets.
- Each octet contains 8 bits.
- Each octet has a decimal value from 0 to 255.

Example:

`192.168.1.10`

Binary representation:

`11000000.10101000.00000001.00001010`

### Types of IP Addresses

**Public IP address:**
- Used for communication across the public internet.
- Globally routable.

**Private IP address:**
- Used inside private networks.
- Not directly routable across the public internet.
- NAT is commonly used to allow private-network devices to access the internet.

Private IPv4 ranges:

| Range | CIDR |
|---|---|
| 10.0.0.0 – 10.255.255.255 | 10.0.0.0/8 |
| 172.16.0.0 – 172.31.255.255 | 172.16.0.0/12 |
| 192.168.0.0 – 192.168.255.255 | 192.168.0.0/16 |

## 3. Subnet Masks

A subnet mask separates an IP address into:

- Network portion
- Host portion

Example:

IP address: `192.168.1.10`

Subnet mask: `255.255.255.0`

The first 24 bits represent the network, and the remaining 8 bits represent hosts.

### Binary Representation

`255.255.255.0`

`11111111.11111111.11111111.00000000`

A binary 1 represents a network bit, while a binary 0 represents a host bit.

### Binary to Decimal Conversion

Bit weights in an 8-bit octet:

`128 64 32 16 8 4 2 1`

Example:

`11110000`

= 128 + 64 + 32 + 16

= 240

Therefore:

`11110000 = 240`

Another example:

`11100000 = 128 + 64 + 32 = 224`

## 4. CIDR Notation

CIDR stands for Classless Inter-Domain Routing.

CIDR represents the number of network bits using a slash notation.

Example:

`192.168.1.10/24`

Here:
- `/24` means 24 network bits.
- Remaining 8 bits are host bits.
- Subnet mask is `255.255.255.0`.

### Common CIDR Prefixes

| CIDR | Subnet Mask | Total Addresses | Traditional Usable Hosts |
|---|---|---:|---:|
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |
| /29 | 255.255.255.248 | 8 | 6 |
| /30 | 255.255.255.252 | 4 | 2 |

### Important Formulas

Host bits:

`32 - CIDR prefix`

Total addresses:

`2^(number of host bits)`

Traditional usable hosts:

`Total addresses - 2`

The subtraction of two accounts for the network and broadcast addresses in ordinary IPv4 subnets. Special cases such as /31 and /32 need separate treatment.

## 5. Subnet Calculation

Subnetting divides a larger network into smaller networks.

### Important Terms

**Network address:** Identifies the subnet.

**Broadcast address:** Used to send traffic to all hosts on a subnet.

**Usable host range:** Addresses available for ordinary host assignment.

**Block size:** The size of each subnet range in the interesting octet.

Formula:

`Block size = 256 - subnet mask value`

### Example 1: /24

Given:

`192.168.1.100/24`

Subnet mask:

`255.255.255.0`

Network address:

`192.168.1.0`

Broadcast address:

`192.168.1.255`

Usable host range:

`192.168.1.1 – 192.168.1.254`

Total addresses: 256

Usable hosts: 254

### Example 2: /26

Given:

`192.168.1.70/26`

Subnet mask:

`255.255.255.192`

Block size:

`256 - 192 = 64`

Subnet ranges:

- 0–63
- 64–127
- 128–191
- 192–255

The IP address 192.168.1.70 belongs to the 64–127 range.

Therefore:

- Network address: `192.168.1.64`
- Broadcast address: `192.168.1.127`
- Usable range: `192.168.1.65 – 192.168.1.126`
- Total addresses: 64
- Usable hosts: 62

### Example 3: /27

Given:

`192.168.1.150/27`

Subnet mask:

`255.255.255.224`

Block size:

`256 - 224 = 32`

Subnet ranges:

- 0–31
- 32–63
- 64–95
- 96–127
- 128–159
- 160–191
- 192–223
- 224–255

The IP address 192.168.1.150 belongs to the 128–159 range.

Therefore:

- Network address: `192.168.1.128`
- Broadcast address: `192.168.1.159`
- Usable range: `192.168.1.129 – 192.168.1.158`
- Total addresses: 32
- Usable hosts: 30

### Example 4: /28

Given:

`10.0.0.50/28`

Subnet mask:

`255.255.255.240`

Block size:

`256 - 240 = 16`

Subnet ranges:

- 0–15
- 16–31
- 32–47
- 48–63
- 64–79

The IP address 10.0.0.50 belongs to the 48–63 range.

Therefore:

- Network address: `10.0.0.48`
- Broadcast address: `10.0.0.63`
- Usable range: `10.0.0.49 – 10.0.0.62`
- Usable hosts: 14

## 6. Linux Network Inspection

Linux provides the `ip` command to inspect network interfaces, addresses and routes.

### Inspect IPv4 Addresses

```bash
ip -4 addr
```

Example observations from my WSL environment:

- `lo` is the loopback interface.
- `eth0` is the WSL virtual network interface.
- IPv4 address on eth0: `172.19.109.5/20`

### Understand the CIDR Prefix

The address `172.19.109.5/20` means:

- IP address: `172.19.109.5`
- Network prefix: `/20`
- Subnet mask: `255.255.240.0`
- Network address: `172.19.96.0`
- Broadcast address: `172.19.111.255`

### Inspect Routing Information

```bash
ip route
```

Example output:

```text
default via 172.19.96.1 dev eth0
172.19.96.0/20 dev eth0
```

Interpretation:

- Default gateway: `172.19.96.1`
- Network route: `172.19.96.0/20`
- Interface: `eth0`

The WSL gateway is part of its virtual networking environment and is not necessarily the physical Wi-Fi router.

## 7. Practical Commands

### Check Network Interfaces

```bash
ip addr
ip -4 addr
ip link
ip -s link
```

### Check Routing Table

```bash
ip route
ip route show default
```

### Test Network Connectivity

```bash
ping -c 4 google.com
```

Ping uses ICMP Echo Requests and Echo Replies to test reachability.

### Test Connectivity Without DNS Lookup

```bash
ping -c 4 8.8.8.8
```

### Check Listening Ports

```bash
ss -tuln
```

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
2. Subnet masks separate network bits from host bits.
3. CIDR notation specifies the number of network bits.
4. Subnetting divides networks into smaller networks.
5. Network and broadcast addresses are not normally assigned to hosts in traditional IPv4 subnets.
6. Block size helps identify the subnet containing a given IP address.
7. `ip addr` displays network interface addresses.
8. `ip route` displays routing information and the default gateway.
9. `ping` tests network reachability using ICMP.
10. `curl` helps inspect HTTP responses.

## 9. Practical Applications in DevOps

- AWS VPC and subnet planning.
- Assigning IP address ranges to cloud resources.
- Configuring Docker networks.
- Understanding Kubernetes networking.
- Troubleshooting connectivity between servers.
- Configuring firewall rules and network access.

