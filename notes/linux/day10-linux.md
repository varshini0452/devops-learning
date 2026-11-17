# Day 10 – Linux Network Debugging and Troubleshooting

**Date:** November 11, 2026

**GitHub upload date:** November 13, 2026

## Goal

Learn how to troubleshoot Linux network connectivity using `ping`, `traceroute`, `ss`, `netstat`, and `curl`.

Understand common network failures, especially "Destination Host Unreachable", and practise identifying possible causes.

---

## 1. Linux Commands Learned Today

| Command | Purpose |
|---|---|
| `ping` | Test network reachability using ICMP |
| `traceroute` | Identify network hops between source and destination |
| `ss` | Inspect network connections and listening ports |
| `netstat` | Older utility for displaying network connections and routing information |
| `curl` | Test communication with web servers and APIs |
| `ip addr` | Display network interfaces and IP addresses |
| `ip route` | Display the routing table |
| `nslookup` | Check DNS name resolution |
| `dig` | Query DNS information |

## 2. Network Debugging Commands

### 2.1 ping – Test Network Connectivity

`ping` uses ICMP Echo Request and Echo Reply packets to test whether a destination responds.

**Syntax:**

```bash
ping <destination>
```

**Practical commands:**

```bash
ping -c 4 127.0.0.1
ping -c 4 8.8.8.8
ping -c 4 google.com
```

Explanation:

- `127.0.0.1` – Loopback address used to test local networking.
- `8.8.8.8` – Google's public DNS server IP address, used here to test external IP connectivity.
- `google.com` – Tests DNS resolution along with network reachability.
- `-c 4` – Sends four packets and stops.

Important output fields:

| Field | Meaning |
|---|---|
| `icmp_seq` | ICMP packet sequence number |
| `ttl` | Time to Live |
| `time` | Round-trip time |
| `packet loss` | Percentage of packets that did not receive replies |

### 2.2 traceroute – Trace Network Path

`traceroute` displays the intermediate network hops between your computer and a destination.

**Syntax:**

```bash
traceroute <destination>
```

**Practical commands:**

```bash
traceroute google.com
traceroute 8.8.8.8
traceroute -n -m 8 -w 1 8.8.8.8
```

Explanation:

- `-n` – Displays numeric IP addresses without DNS lookups.
- `-m 8` – Sets the maximum number of hops to eight.
- `-w 1` – Waits one second for each probe.

Important points:

- Each numbered line represents a network hop.
- `* * *` means the probe did not receive a response within the timeout.
- A missing response does not necessarily mean the network is broken. Routers may filter traceroute probes.

### 2.3 ss – Inspect Network Connections and Ports

`ss` is a modern Linux utility for inspecting sockets and network connections.

**Practical commands:**

```bash
ss -tuln
sudo ss -tulpn
```

Explanation:

| Option | Meaning |
|---|---|
| `-t` | TCP sockets |
| `-u` | UDP sockets |
| `-l` | Listening sockets |
| `-n` | Numeric addresses and ports |
| `-p` | Process information |

Example:

```text
Netid  State   Local Address:Port
tcp    LISTEN  0.0.0.0:22
tcp    LISTEN  0.0.0.0:80
```

Interpretation:

- `LISTEN` – A TCP service is waiting for incoming connections.
- Port `22` – Commonly used by SSH.
- Port `80` – Commonly used by HTTP.
- `0.0.0.0` – Listening on all IPv4 interfaces.

To inspect a specific port:

```bash
sudo ss -tulpn | grep ':80'
```

### 2.4 netstat – Older Network Inspection Utility

`netstat` is an older Linux networking tool. `ss` is generally preferred on modern Linux systems.

Common commands:

```bash
netstat -tuln
netstat -rn
netstat -an
```

Explanation:

- `-tuln` – Displays TCP and UDP listening sockets.
- `-rn` – Displays the routing table.
- `-an` – Displays all connections and listening sockets using numeric addresses.

**Note:** `netstat` belongs to the `net-tools` package. It is optional for this practice because `ss` provides the essential modern functionality.

### 2.5 curl – Test Web Server Communication

`curl` is a command-line tool used to transfer data through URLs and communicate with web servers and APIs.

**Practical commands:**

```bash
curl https://google.com
curl -I https://google.com
curl -v https://google.com
curl -IL https://google.com
```

Explanation:

| Option | Meaning |
|---|---|
| `-I` | Sends a HEAD request and displays response headers |
| `-v` | Enables verbose debugging output |
| `-L` | Follows HTTP redirects |
| `-o` | Saves response output to a file |

Difference between `-I` and `-v`:

- `curl -I` displays HTTP response headers without downloading the response body.
- `curl -v` displays detailed communication, including connection establishment, TLS handshake, HTTP request, and response.

To display only the HTTP status code:

```bash
curl -o /dev/null -s -w "%{http_code}\n" https://google.com
```

Common HTTP status codes:

| Status Code | Meaning |
|---|---|
| 200 | OK |
| 301 | Permanent redirect |
| 302 | Temporary redirect |
| 400 | Bad request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not found |
| 500 | Internal server error |
| 502 | Bad gateway |
| 503 | Service unavailable |

---

## 3. Troubleshooting Network Connectivity

Network troubleshooting means identifying where communication between two systems is failing.

### Scenario 1: Local Network or Host Unreachable

**Problem:** A computer cannot reach another device on its local network.

Possible causes:

- Network interface is down.
- Incorrect IP address or subnet mask.
- Destination device is offline.
- Local network connectivity or address resolution problem.

**Troubleshooting commands:**

```bash
ip addr
ip route
ping -c 4 127.0.0.1
ping -c 4 <destination-ip>
```

Check:

- Whether the network interface is UP.
- Whether the computer has a valid IP address.
- Whether the destination belongs to the expected subnet.
- Whether the destination responds.

### Scenario 2: Gateway or Routing Problem

**Problem:** The computer cannot reach an external IP address.

Possible causes:

- Missing default route.
- Incorrect gateway.
- Gateway or upstream network problem.
- Firewall blocking traffic.

**Troubleshooting commands:**

```bash
ip route
ping -c 4 <gateway-ip>
ping -c 4 8.8.8.8
traceroute 8.8.8.8
```

Check:

- Whether a default route exists.
- Whether the gateway responds.
- Where the route stops responding.

A gateway that does not respond to ping is not necessarily unavailable. Some gateways block ICMP.

### Scenario 3: Server Reachable but Website Unavailable

**Problem:** A server responds to ping, but its website does not load.

Possible causes:

- Web server is stopped.
- Required port is not listening.
- Firewall blocks the port.
- Application is not responding.
- Service is listening on the wrong network interface.

**Troubleshooting commands:**

```bash
ping -c 4 <server-ip>
sudo ss -tulpn
curl -v http://<server-ip>
```

If using Nginx:

```bash
sudo service nginx status
curl -I http://localhost
```

Interpretation:

| Result | Possible cause |
|---|---|
| Ping succeeds, port not listening | Service may be stopped |
| Connection refused | Connection rejected, often because no service is listening |
| Connection timed out | Firewall, routing or service responsiveness issue |
| HTTP 200 | Successful HTTP response |
| HTTP 404 | Server responded, but requested resource was not found |

**Important:** Ping tests ICMP connectivity. Curl tests application-level communication. A server may block ping while still serving HTTP requests.

---

## 4. Practical Network Debugging

### 4.1 Inspect Network Configuration

```bash
ip addr
ip -4 addr
ip route
```

### 4.2 Test Local and External Connectivity

```bash
ping -c 4 127.0.0.1
ping -c 4 <gateway-ip>
ping -c 4 8.8.8.8
ping -c 4 google.com
```

### 4.3 Inspect Network Routes

```bash
traceroute -n -m 8 -w 1 8.8.8.8
```

### 4.4 Inspect Listening Ports

```bash
ss -tuln
sudo ss -tulpn
```

### 4.5 Test Web Communication

```bash
curl -I https://google.com
curl -v https://google.com
curl -o /dev/null -s -w "%{http_code}\n" https://google.com
```

---

## 5. Practical Observations from WSL2

My Ubuntu WSL2 environment was used for network debugging.

Observed network configuration:

| Item | Observed value |
|---|---|
| Network interface | eth0 |
| WSL IP address | 172.19.109.5 |
| Default gateway | 172.19.96.1 |
| Subnet | 172.19.96.0/20 |

Observed connectivity tests:

| Test | Result |
|---|---|
| Ping 127.0.0.1 | 4 received, 0% packet loss |
| Ping 172.19.96.1 | 0 received, 100% packet loss |
| Ping 8.8.8.8 | 3 received, 25% packet loss |
| Ping google.com | 4 received, 0% packet loss |

Observations:

- Local loopback networking worked.
- The gateway did not respond to ICMP ping.
- External IP connectivity worked, although one packet was lost in the short test.
- DNS successfully resolved google.com to 172.217.24.14.
- The domain responded successfully to all four ping requests.

A gateway that does not reply to ping does not automatically indicate a gateway failure. The results must be interpreted alongside other network tests.

### curl Observations

Command:

```bash
curl -I https://google.com
```

Observed response:

```text
HTTP/2 301
location: https://www.google.com/
```

This confirmed that the server returned a permanent redirect.

Command:

```bash
curl -o /dev/null -s -w "%{http_code}\n" https://google.com
```

Observed output:

```text
301
```

Command:

```bash
curl -v https://google.com
```

Observations:

- DNS resolution succeeded.
- TCP connection to port 443 succeeded.
- TLS 1.3 handshake succeeded.
- SSL certificate verification succeeded.
- HTTP/2 request was sent.
- Server returned HTTP 301.

---

## 6. Key Learnings

1. `ping` checks network reachability using ICMP.
2. `traceroute` helps identify network hops and possible routing problems.
3. `ss` displays listening ports and network sockets.
4. `netstat` is an older alternative to `ss`.
5. `curl` tests communication with web servers and APIs.
6. `curl -I` displays HTTP response headers.
7. `curl -v` provides detailed connection and HTTP debugging information.
8. `ip addr` displays network interface configuration.
9. `ip route` displays routing information and the default gateway.
10. A host-unreachable error requires investigation of the local network, routing and destination.
11. A failed ping does not always mean a server or gateway is unavailable.
12. DNS resolution, IP connectivity, TCP connections and HTTP responses are different stages of network communication.

---

## 7. Practical Applications in DevOps

These commands are useful when:

- A deployed application is not reachable.
- A server cannot communicate with another server.
- A website returns an HTTP error.
- A service is not listening on the expected port.
- A firewall or routing issue prevents communication.
- A deployment succeeds but the application cannot be accessed.

Network debugging is an important skill for Linux administration, cloud infrastructure, Docker, Kubernetes and CI/CD troubleshooting.

