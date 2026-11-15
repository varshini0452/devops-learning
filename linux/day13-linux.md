# Day 13 – Linux Firewalls, Routing, Browser Networking and Troubleshooting

**Date:** November 14, 2026 

**GitHub upload date:** November 15, 2026

**Goal:** Understand Linux firewall management, basic routing, how a browser connects to a website, and how to troubleshoot common network issues.

---

# 1. Firewalls in Linux

## 1.1 What is a Firewall?

A firewall is a network security mechanism that monitors and controls incoming and outgoing network traffic based on predefined rules.

It decides whether network traffic should be:

- **Allowed:** Traffic is permitted.
- **Blocked:** Traffic is denied.
- **Dropped:** Traffic is silently discarded.

### Why do we need a firewall?

- Prevent unauthorized network access.
- Protect services running on a Linux server.
- Control which ports are accessible.
- Restrict unwanted incoming and outgoing connections.
- Reduce exposure to network-based attacks.

### Example

Suppose a Linux server runs:

- SSH on port `22`
- HTTP on port `80`
- HTTPS on port `443`

If the firewall allows only ports `22` and `443`, users can access SSH and HTTPS, but incoming HTTP traffic is blocked.

## 1.2 Common Network Ports

| Port | Protocol / Service | Purpose |
|---|---|---|
| 22 | SSH | Remote server access |
| 53 | DNS | Domain name resolution |
| 80 | HTTP | Unencrypted web traffic |
| 443 | HTTPS | Encrypted web traffic |
| 3306 | MySQL | Database connections |
| 5432 | PostgreSQL | Database connections |
| 8080 | Common alternate HTTP port | Web applications and testing |

**Important:** A port number alone does not guarantee that a service is running. A process must be listening on that port.

---

# 2. UFW – Uncomplicated Firewall

## 2.1 What is UFW?

UFW stands for **Uncomplicated Firewall**.

It is a user-friendly firewall management tool commonly used on Ubuntu Linux.

It provides a simpler way to manage firewall rules without manually writing complex packet-filtering rules.

## 2.2 Check Firewall Status

```bash
sudo ufw status
```

Displays whether UFW is active and lists configured rules.

```bash
sudo ufw status verbose
```

Displays additional information, such as default policies and logging status.

Possible output:

```text
Status: active

To                         Action      From
--                         ------      ----
22                         ALLOW       Anywhere
80                         ALLOW       Anywhere
443                        ALLOW       Anywhere
```

This means incoming traffic to ports 22, 80, and 443 is allowed from any IPv4 or IPv6 source covered by those rules.

## 2.3 Enable and Disable UFW

Enable the firewall:

```bash
sudo ufw enable
```

Disable the firewall:

```bash
sudo ufw disable
```

Check status:

```bash
sudo ufw status
```

**Important:** Do not enable a firewall on a remote server without first ensuring that SSH access is allowed.

## 2.4 Allow Traffic Through a Port

Allow SSH:

```bash
sudo ufw allow 22
```

Allow HTTP:

```bash
sudo ufw allow 80
```

Allow HTTPS:

```bash
sudo ufw allow 443
```

Allow a custom port:

```bash
sudo ufw allow 8080
```

Deny a port:

```bash
sudo ufw deny 8080
```

Delete a rule:

```bash
sudo ufw delete allow 80
```

List rules with numbers:

```bash
sudo ufw status numbered
```

Reload firewall rules:

```bash
sudo ufw reload
```

## 2.5 Allow SSH Before Enabling UFW

This is especially important when managing a remote Linux server.

Correct order:

```bash
sudo ufw allow OpenSSH
sudo ufw enable
```

Why?

- SSH commonly uses port 22.
- If UFW is enabled without allowing SSH, incoming SSH traffic may be blocked.
- You may lose remote access to the server.
- Recovery may require console access or another management channel.

**Best practice:** Confirm the SSH rule and test access before closing an existing remote session.

## 2.6 UFW Rule Summary

| Command | Purpose |
|---|---|
| `sudo ufw status` | Check firewall status |
| `sudo ufw status verbose` | View detailed status |
| `sudo ufw enable` | Enable firewall |
| `sudo ufw disable` | Disable firewall |
| `sudo ufw allow 22` | Allow port 22 |
| `sudo ufw allow 80` | Allow port 80 |
| `sudo ufw allow 443` | Allow port 443 |
| `sudo ufw deny 8080` | Deny port 8080 |
| `sudo ufw delete allow 80` | Delete an allow rule |
| `sudo ufw status numbered` | Display numbered rules |
| `sudo ufw reload` | Reload firewall rules |

---

# 3. iptables Basics

## 3.1 What is iptables?

`iptables` is a Linux command-line interface used to manage packet-filtering rules.

It provides more detailed control over network traffic than the basic UFW commands.

UFW is easier for beginners, while iptables exposes lower-level firewall rule management.

Modern Linux systems may use the nftables framework, with iptables commands sometimes provided through a compatibility layer.

## 3.2 View iptables Rules

```bash
sudo iptables -L
```

Lists firewall rules.

```bash
sudo iptables -L -n -v
```

Displays detailed rules using numeric addresses and ports.

```bash
sudo iptables -S
```

Displays rules in a command-style format.

```bash
sudo iptables -L INPUT -n
```

Lists only the INPUT chain.

### Meaning of Common Options

| Option | Meaning |
|---|---|
| `sudo` | Run with administrator privileges |
| `-L` | List rules |
| `-n` | Display numeric IP addresses and ports |
| `-v` | Verbose output, including packet and byte counters |
| `-S` | Display rules in command format |

## 3.3 Main iptables Chains

A chain is a collection of rules used to inspect packets.

| Chain | Purpose |
|---|---|
| INPUT | Traffic coming into the local machine |
| OUTPUT | Traffic leaving the local machine |
| FORWARD | Traffic passing through the machine |

### Example

Suppose a Linux server receives an SSH connection.

The incoming packet is evaluated through the INPUT chain.

If the rule allows it, the packet can reach the SSH service, assuming the service is listening and no other control blocks it.

## 3.4 Common iptables Targets

| Target | Meaning |
|---|---|
| ACCEPT | Allow the packet |
| DROP | Silently discard the packet |
| REJECT | Block the packet and send a rejection response |

### Difference between DROP and REJECT

- **DROP:** The sender receives no explicit rejection response and may eventually time out.
- **REJECT:** The sender receives an explicit rejection response.

## 3.5 UFW vs iptables

| UFW | iptables |
|---|---|
| Beginner-friendly | Lower-level interface |
| Simple commands | More detailed rule management |
| Commonly used for basic firewall administration | Useful for advanced packet filtering |
| Easier to maintain simple rules | More complex rule configuration |

**Safety:** Avoid running unfamiliar firewall commands, flushing rules, or adding DROP rules on production systems. Incorrect rules can block SSH and disrupt services.

---

# 4. Linux Routing Basics

## 4.1 What is Routing?

Routing is the process of deciding where network packets should go to reach their destination.

A Linux machine checks its routing table to determine:

- Whether the destination is on a directly connected network.
- Which network interface should be used.
- Which next-hop gateway should receive the packet.
- Whether a default route is available.

## 4.2 Important Networking Terms

| Term | Meaning |
|---|---|
| IP address | Identifies a device on a network |
| Subnet | Defines a range of IP addresses |
| Gateway | Router used to reach another network |
| Default gateway | Gateway used when no more specific route matches |
| Routing table | Contains available network routes |
| Next hop | Next router or destination to which a packet is sent |
| Network interface | Connection used for network communication, such as `eth0` |

## 4.3 View Network Interfaces and IP Addresses

```bash
ip addr
```

Displays network interfaces and their assigned IP addresses.

```bash
ip link
```

Displays network interface information and link state.

Example:

```text
eth0: <BROADCAST,MULTICAST,UP,LOWER_UP>
    inet 192.168.1.10/24
```

Here:

- `eth0` is the network interface.
- `192.168.1.10` is its IP address.
- `/24` is the subnet prefix length.

## 4.4 View the Routing Table

```bash
ip route
```

Example output:

```text
default via 192.168.1.1 dev eth0
192.168.1.0/24 dev eth0 proto kernel scope link
```

### Understanding the Output

**First route:**

```text
default via 192.168.1.1 dev eth0
```

- `default` – Used when no more specific route matches.
- `via 192.168.1.1` – Send traffic to this gateway.
- `dev eth0` – Use the eth0 interface.

**Second route:**

```text
192.168.1.0/24 dev eth0
```

- `192.168.1.0/24` – Directly connected network.
- `dev eth0` – Use eth0 to reach devices in this network.

## 4.5 How Does Linux Choose a Route?

Linux uses the most specific matching route.

Example routing table:

```text
default via 192.168.1.1 dev eth0
192.168.1.0/24 dev eth0
```

Consider two destinations.

**Destination 1: `192.168.1.50`**

- It belongs to `192.168.1.0/24`.
- It is on the directly connected subnet.
- Linux sends traffic directly through `eth0`.
- It does not need to use the default gateway.

**Destination 2: `8.8.8.8`**

- It does not belong to `192.168.1.0/24`.
- No more specific route matches.
- Linux uses the default gateway `192.168.1.1`.

This is why the default gateway is not used for every destination.

## 4.6 Find the Route for a Specific Destination

```bash
ip route get 8.8.8.8
```

Displays the route Linux would select for that destination.

This is useful when troubleshooting routing problems.

## 4.7 Test Gateway Connectivity

First, identify the gateway:

```bash
ip route
```

Then test the actual gateway IP:

```bash
ping -c 4 <gateway-IP>
```

Replace `<gateway-IP>` with the gateway shown in your routing table.

## 4.8 Firewall vs Routing

| Firewall | Routing |
|---|---|
| Controls whether traffic is permitted | Determines where traffic should go |
| Uses filtering rules | Uses routing table |
| Can allow or block traffic | Selects the next hop and interface |

**Remember:** Routing decides the path. Firewall rules control whether traffic is allowed.

---

# 5. How a Browser Reaches a Website

This is an important networking concept because it combines DNS, IP addressing, routing, TCP, TLS, and HTTP.

Consider entering:

```text
https://www.example.com
```

The typical HTTPS connection flow over TCP is explained below.

## 5.1 Step 1 – URL Processing

The browser identifies:

- Protocol: HTTPS
- Domain: `www.example.com`
- Default port: `443`

The browser needs the server's IP address to establish a network connection.

## 5.2 Step 2 – DNS Resolution

DNS stands for **Domain Name System**.

It translates domain names into IP addresses.

Example:

```text
www.example.com → IP address
```

The browser and operating system may check cached DNS information first.

If a suitable cached result is unavailable, the system resolver performs the lookup using its configured name-resolution sources.

The resulting IP address is used to contact the server.

Useful command:

```bash
getent hosts google.com
```

This checks hostname resolution through the system's configured name-service mechanism. It may use `/etc/hosts`, DNS, or other configured sources.

Check resolver configuration:

```bash
cat /etc/resolv.conf
```

This displays DNS resolver configuration, commonly including `nameserver` entries.

## 5.3 Step 3 – Routing

After obtaining the server IP address, the operating system determines how to reach it.

It checks the routing table.

- If the destination belongs to the local subnet, traffic is sent directly.
- If the destination belongs to another network, traffic is forwarded through the appropriate gateway.
- If no more specific route matches, the default gateway is used.

Useful command:

```bash
ip route
```

## 5.4 Step 4 – TCP Three-Way Handshake

TCP stands for **Transmission Control Protocol**.

It establishes a reliable transport connection between the client and server.

The three steps are:

1. **SYN:** Client requests to establish a TCP connection.
2. **SYN-ACK:** Server acknowledges the request and responds.
3. **ACK:** Client acknowledges the server's response.

The TCP connection is now established.

### TCP Handshake Diagram

```text
Client                         Server
  |                               |
  | -------- SYN ---------------> |
  |                               |
  | <------ SYN-ACK ------------- |
  |                               |
  | -------- ACK ---------------> |
  |                               |
  |      TCP connection ready     |
```

**Important:** TCP establishes the transport connection. It does not encrypt the data or send the HTTP request by itself.

## 5.5 Step 5 – TLS Handshake

TLS stands for **Transport Layer Security**.

It provides secure communication between the browser and the server.

It provides:

- Encryption – Protects data from being read by unauthorized parties.
- Authentication – Helps verify the server's identity using its certificate.
- Integrity – Helps detect unauthorized changes to transmitted data.

Simplified TLS handshake:

1. Client sends a ClientHello with supported security parameters.
2. Server responds with a ServerHello and its certificate.
3. Browser verifies the server certificate.
4. Client and server establish shared cryptographic keys.
5. Handshake completes and secure communication can begin.

**Important:** TLS does not simply mean that a key is generated. It involves negotiation, certificate verification, and secure key establishment.

## 5.6 Step 6 – HTTP Request and Response

HTTP stands for **Hypertext Transfer Protocol**.

It is used for communication between the browser and web server.

After the secure connection is established, the browser sends an HTTP request inside TLS.

Example request:

```http
GET / HTTP/1.1
Host: www.example.com
```

The server processes the request and sends an HTTP response.

Example response:

```http
HTTP/1.1 200 OK
Content-Type: text/html
```

The response may contain HTML, JSON, images, or other content.

Common response codes:

- `200 OK` – Request successful.
- `301 Moved Permanently` – Permanent redirect.
- `302 Found` – Temporary redirect.
- `403 Forbidden` – Access denied.
- `404 Not Found` – Requested resource not found.
- `500 Internal Server Error` – Server-side error.
- `502 Bad Gateway` – Gateway or proxy received an invalid upstream response.
- `503 Service Unavailable` – Service temporarily unavailable.
- `504 Gateway Timeout` – Upstream server did not respond in time.

## 5.7 Step 7 – Browser Rendering

The browser receives and processes the returned content.

It may:

- Parse HTML.
- Apply CSS styling.
- Execute JavaScript.
- Download images, fonts, and other resources.
- Build and display the webpage.

The browser may make additional requests for these resources.

## 5.8 Complete Browser-to-Website Flow

```text
User enters URL
       |
       v
URL Processing
       |
       v
DNS Resolution
       |
       v
Obtain Server IP
       |
       v
Routing Decision
       |
       v
TCP Three-Way Handshake
       |
       v
TLS Handshake
       |
       v
HTTP Request
       |
       v
Server Processes Request
       |
       v
HTTP Response
       |
       v
Browser Renders Website
```

### Quick Revision: Networking Protocols

| Protocol | Main Responsibility |
|---|---|
| DNS | Resolves domain names into IP addresses |
| IP | Provides addressing and packet delivery between networks |
| TCP | Provides reliable transport |
| TLS | Secures communication |
| HTTP | Handles web requests and responses |
| HTTPS | HTTP communication protected by TLS |

**Note:** This is the common HTTPS-over-TCP flow. HTTP/3 uses QUIC over UDP instead of TCP, so it does not follow the TCP three-way handshake described above.

---

# 6. Linux Networking Troubleshooting

Troubleshooting should be systematic. Do not randomly restart services or change firewall rules without identifying the problem.

## 6.1 Check IP Address and Network Interface

```bash
ip addr
```

Purpose:

- Check whether the interface has an IP address.
- Check interface state.
- Identify the network interface being used.

## 6.2 Check Routing Table

```bash
ip route
```

Purpose:

- Check whether a default route exists.
- Identify the gateway.
- Check directly connected networks.

## 6.3 Check the Selected Route

```bash
ip route get 8.8.8.8
```

Purpose:

- Identify which interface and next hop Linux selects for a destination.

## 6.4 Test Network Connectivity

Test an IP address:

```bash
ping -c 4 8.8.8.8
```

Test a hostname:

```bash
ping -c 4 google.com
```

Purpose:

- Check basic IP connectivity.
- Compare connectivity to an IP address and a hostname.

**Important:** Ping uses ICMP. A failed ping does not necessarily mean the server is unavailable; ICMP may be blocked.

## 6.5 Check DNS Resolution

```bash
getent hosts google.com
```

Purpose:

- Check whether the system can resolve the hostname.

View resolver configuration:

```bash
cat /etc/resolv.conf
```

Purpose:

- Inspect configured DNS nameservers and related resolver settings.

Do not edit this file blindly. On Ubuntu and WSL, resolver configuration may be generated or managed by other services.

## 6.6 Check Listening Ports

```bash
ss -tuln
```

Purpose:

- View listening TCP and UDP sockets.

Options:

| Option | Meaning |
|---|---|
| `-t` | TCP sockets |
| `-u` | UDP sockets |
| `-l` | Listening sockets |
| `-n` | Numeric addresses and port numbers |

For more process information:

```bash
sudo ss -tulnp
```

The `-p` option displays associated processes when permissions allow.

## 6.7 Check HTTP/HTTPS Connectivity

Check response headers:

```bash
curl -I https://example.com
```

Purpose:

- Send an HTTP HEAD request.
- Inspect response status and headers.

Inspect connection details:

```bash
curl -v https://example.com
```

Purpose:

- Display detailed connection, TLS, and HTTP diagnostic information.

## 6.8 Trace Network Hops

```bash
traceroute 8.8.8.8
```

Purpose:

- Show the network hops taken toward a destination, where intermediate devices respond.

Some routers do not respond to traceroute probes, so missing hops do not always indicate a failure.

## 6.9 Check Firewall Rules

UFW:

```bash
sudo ufw status verbose
```

iptables:

```bash
sudo iptables -L -n -v
```

Purpose:

- Check whether firewall rules may be blocking network traffic.

---

# 7. Common Networking Problems and Their Solutions

## Scenario 1 – IP Address Works, but Domain Name Does Not

**Symptoms:**

```bash
ping -c 4 8.8.8.8
```

Works, but:

```bash
getent hosts google.com
```

Fails.

**Likely issue:** DNS resolution.

**What to check:**

```bash
getent hosts google.com
cat /etc/resolv.conf
```

Check the resolver configuration and whether the configured DNS service is reachable.

## Scenario 2 – SSH Stops Working After Enabling UFW

**Possible cause:**

SSH was not allowed before enabling the firewall.

**Prevention:**

```bash
sudo ufw allow OpenSSH
sudo ufw enable
```

**Recovery:** If remote access is already lost, use the server's console or another authorized management channel to correct the firewall rules.

## Scenario 3 – Domain Resolves, but Connection Is Refused

**Meaning:** The destination is reachable enough to return a refusal, but the connection to the requested service or port is not being accepted.

**Possible causes:**

- Application is not running.
- Service is not listening on the expected port.
- Wrong port is being used.
- Firewall is actively rejecting the connection.
- Service is bound to a different interface.

**Commands to check:**

```bash
systemctl status nginx
sudo ss -tulnp
sudo ufw status verbose
```

Check service logs if necessary.

## Scenario 4 – Connection Timeout

**Possible causes:**

- Firewall silently drops packets.
- Incorrect routing.
- Server is unavailable.
- Network path is failing.
- Upstream service does not respond.

**Commands to check:**

```bash
ip route
ping -c 4 8.8.8.8
traceroute 8.8.8.8
```

Also inspect firewall rules and service logs.

## Scenario 5 – Website Returns 404

**Meaning:** The requested resource or path was not found.

**Possible causes:**

- Incorrect URL.
- Missing file or route.
- Incorrect web-server configuration.

Check the URL and application routes.

## Scenario 6 – Website Returns 502 or 503

**502 Bad Gateway:**

- Reverse proxy cannot get a valid response from its upstream server.
- Backend service may be down or misconfigured.

**503 Service Unavailable:**

- Service may be overloaded, unavailable, or temporarily unable to process requests.

Check backend service status, reverse-proxy configuration, and application logs.

---

# 8. Practical Troubleshooting Workflow

When a website or network service is not working, follow this order:

| Step | What to investigate | Command |
|---|---|---|
| 1 | IP address and interface | `ip addr` |
| 2 | Routing table | `ip route` |
| 3 | Selected route | `ip route get 8.8.8.8` |
| 4 | IP connectivity | `ping -c 4 8.8.8.8` |
| 5 | DNS resolution | `getent hosts google.com` |
| 6 | DNS configuration | `cat /etc/resolv.conf` |
| 7 | Listening ports | `sudo ss -tulnp` |
| 8 | Firewall rules | `sudo ufw status verbose` |
| 9 | HTTP response | `curl -I https://example.com` |
| 10 | Detailed connection diagnostics | `curl -v https://example.com` |

The order is a guide, not a rigid rule. Choose the checks that match the observed symptom.

---

# 9. Important Differences to Remember

| Concept | What it does |
|---|---|
| Firewall | Allows or blocks network traffic |
| Routing | Determines where packets should go |
| DNS | Resolves domain names to IP addresses |
| TCP | Establishes reliable transport |
| TLS | Provides secure communication |
| HTTP | Handles application-level web requests and responses |
| Port | Identifies a network service endpoint |
| Gateway | Forwards traffic to another network |

### Common Mistakes

1. Assuming the default gateway is used for every destination. It is used only when no more specific route matches.
2. Assuming a successful TCP handshake means TLS and HTTP have also succeeded.
3. Assuming TCP provides encryption. TLS provides encryption.
4. Assuming a failed ping always means a server is down.
5. Assuming a domain-resolution failure is a routing problem.
6. Enabling UFW on a remote server without allowing SSH first.
7. Assuming a port is available just because the firewall allows it. A service must also be listening.
8. Randomly restarting services before checking the actual failure.

---

# 10. Day 13 Quick Revision Checklist

Use this checklist before interviews, practical work, or revising Linux networking.

## Firewall

- [ ] Explain what a firewall does.
- [ ] Know ports 22, 53, 80, and 443.
- [ ] Explain UFW and its purpose.
- [ ] Check UFW status and enable or disable it.
- [ ] Allow, deny, and delete firewall rules.
- [ ] Explain why SSH must be allowed before enabling UFW on a remote server.
- [ ] Explain iptables.
- [ ] Know INPUT, OUTPUT, and FORWARD chains.
- [ ] Know ACCEPT, DROP, and REJECT targets.
- [ ] Understand `-L`, `-n`, `-v`, and `-S`.

## Routing

- [ ] Explain routing and its purpose.
- [ ] Understand IP address, subnet, gateway, and default route.
- [ ] Read a basic `ip route` output.
- [ ] Identify the directly connected subnet.
- [ ] Explain how Linux selects the most specific matching route.
- [ ] Explain when the default gateway is used.
- [ ] Use `ip addr`, `ip route`, and `ip route get`.

## Browser Networking

- [ ] Explain DNS resolution.
- [ ] Explain the role of routing.
- [ ] Describe the TCP three-way handshake.
- [ ] Explain TLS encryption and certificate authentication.
- [ ] Explain HTTP requests and responses.
- [ ] Describe how the browser renders a website.
- [ ] Distinguish TCP, TLS, HTTP, and HTTPS.

## Troubleshooting

- [ ] Check IP address and interfaces.
- [ ] Check routing and gateway.
- [ ] Test IP connectivity.
- [ ] Troubleshoot DNS resolution.
- [ ] Check resolver configuration.
- [ ] Inspect listening ports.
- [ ] Check firewall rules.
- [ ] Use curl to inspect HTTP responses.
- [ ] Understand connection refused vs timeout.
- [ ] Recognize common HTTP error codes.

---

# 11. Final Summary

Day 13 covers four major areas:

1. **Firewalls:** Control network access using UFW and iptables.
2. **Routing:** Determine the next hop and network interface for outgoing packets.
3. **Browser networking:** Understand how DNS, routing, TCP, TLS, and HTTP work together when opening a website.
4. **Troubleshooting:** Diagnose network failures systematically instead of making random configuration changes.

**Core principle:** Identify the failing layer first, then investigate the relevant configuration, service, or network path.
