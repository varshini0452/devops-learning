# Day 9 – DNS, HTTP/HTTPS, TCP vs UDP and Ports

**Date:** November 10, 2026

**GitHub upload date:** November 12, 2026

## Goal

- Understand DNS and how domain names resolve into IP addresses.
- Understand HTTP and HTTPS communication.
- Learn the differences between TCP and UDP.
- Understand network ports and commonly used port numbers.
- Practise DNS lookups using `dig` and `nslookup`.
- Inspect website connections using `curl -v`.

## 1. Linux Commands Learned Today

| Command | Purpose |
|---|---|
| `dig google.com` | Performs a DNS lookup |
| `dig +short google.com` | Displays DNS answers in a short format |
| `dig google.com A` | Queries IPv4 address records |
| `dig google.com AAAA` | Queries IPv6 address records |
| `dig google.com MX` | Queries mail server records |
| `nslookup google.com` | Performs a DNS lookup |
| `nslookup -type=MX google.com` | Queries MX records |
| `curl -v https://google.com` | Displays detailed connection and HTTP information |
| `curl -I https://google.com` | Retrieves HTTP response headers |
| `curl -IL https://google.com` | Follows redirects and displays response headers |
| `ss -tuln` | Displays listening TCP and UDP ports |
| `sudo ss -tulpn` | Displays listening ports with process information |

## 2. DNS – Domain Name System

DNS stands for Domain Name System.

DNS translates human-readable domain names into IP addresses so computers can communicate with servers.

Example:

`google.com → IP address`

When a user enters a website address in a browser:

1. The computer requests the IP address of the domain.
2. A DNS resolver looks up the requested domain.
3. The resolver returns an IP address.
4. The computer uses that address to connect to the website server.

### Important DNS Records

| Record | Purpose |
|---|---|
| A | Maps a domain name to an IPv4 address |
| AAAA | Maps a domain name to an IPv6 address |
| CNAME | Creates an alias for another domain name |
| MX | Identifies mail servers |
| NS | Identifies authoritative name servers |
| TXT | Stores text information used for verification and email security |

### DNS Troubleshooting

If a website is not opening, DNS resolution may be the problem.

Check domain resolution:

```bash
dig google.com
nslookup google.com
```

Check network connectivity using an IP address:

```bash
ping -c 4 8.8.8.8
```

If IP connectivity works but domain resolution fails, investigate DNS configuration and the resolver.

## 3. HTTP and HTTPS

### HTTP – Hypertext Transfer Protocol

HTTP is an application-layer protocol used for communication between web clients and web servers.

Example:

When a browser opens a website:

1. The client sends an HTTP request.
2. The server processes the request.
3. The server returns an HTTP response.
4. The browser displays the content.

### Common HTTP Methods

| Method | Purpose |
|---|---|
| GET | Retrieves data |
| POST | Submits or creates data |
| PUT | Replaces a resource |
| PATCH | Partially updates a resource |
| DELETE | Deletes a resource |

### Common HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 301 | Permanent redirect |
| 302 | Temporary redirect |
| 400 | Bad request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not found |
| 500 | Internal server error |
| 502 | Bad gateway |
| 503 | Service unavailable |

### HTTPS – HTTP Secure

HTTPS is HTTP protected using TLS encryption.

It helps protect data exchanged between a client and a server.

| HTTP | HTTPS |
|---|---|
| Not encrypted by itself | Encrypted using TLS |
| Default port 80 | Default port 443 |
| Does not require TLS certificates | Uses TLS certificates |
| Data is not protected by TLS | Protects data in transit |

HTTPS is commonly used for secure websites, login pages, payment applications and APIs.

## 4. TCP vs UDP

TCP and UDP are transport-layer protocols used for communication between applications.

### TCP – Transmission Control Protocol

TCP is connection-oriented and provides reliable, ordered data delivery.

Important characteristics:

- Establishes a connection before normal data transfer.
- Uses acknowledgements.
- Uses sequence numbers.
- Retransmits missing data.
- Maintains the order of received data.
- Provides flow control and congestion control.

Examples:

- HTTPS over TCP
- SSH
- Database connections

### TCP Three-Way Handshake

TCP establishes a connection using three steps:

1. SYN – Client requests a connection.
2. SYN-ACK – Server acknowledges and responds.
3. ACK – Client acknowledges the response.

After the handshake, data transfer can begin.

### UDP – User Datagram Protocol

UDP is connectionless and does not guarantee delivery, ordering or retransmission.

Important characteristics:

- No connection establishment handshake.
- No built-in delivery acknowledgement.
- No built-in retransmission.
- Lower protocol overhead than TCP.
- Useful for applications that prioritize low latency.

Examples:

- DNS queries
- Online gaming
- Voice and video communication
- Real-time streaming

### TCP vs UDP Comparison

| TCP | UDP |
|---|---|
| Connection-oriented | Connectionless |
| Reliable delivery | No delivery guarantee |
| Ordered data delivery | No ordering guarantee |
| Uses acknowledgements | No built-in acknowledgements |
| Retransmits lost data | No built-in retransmission |
| Higher protocol overhead | Lower protocol overhead |
| Used by SSH and conventional HTTPS | Used by DNS and real-time applications |

UDP is not automatically faster in every situation. Actual performance depends on the application and network conditions.

## 5. Network Ports

A port number identifies an application or service endpoint on a device.

An IP address identifies a network interface, while a port helps deliver network traffic to the correct application.

Example:

`192.168.1.10:22`

- IP address: `192.168.1.10`
- Port number: `22`
- Common service: SSH

Port numbers range from 0 to 65535.

### Important Port Numbers

| Port | Service | Transport |
|---:|---|---|
| 20, 21 | FTP | TCP |
| 22 | SSH | TCP |
| 25 | SMTP | TCP |
| 53 | DNS | UDP and TCP |
| 67, 68 | DHCP | UDP |
| 80 | HTTP | TCP |
| 110 | POP3 | TCP |
| 123 | NTP | UDP |
| 143 | IMAP | TCP |
| 443 | HTTPS | TCP; HTTP/3 uses QUIC over UDP |
| 3306 | MySQL | TCP |
| 5432 | PostgreSQL | TCP |

### Port Number Ranges

- 0–1023: Well-known ports.
- 1024–49151: Registered ports.
- 49152–65535: Dynamic or private ports.

A server can run multiple services on the same IP address by using different port numbers.

## 6. Practical Commands

### A. DNS Lookup Using dig

```bash
dig google.com
```

Displays detailed DNS query information.

```bash
dig +short google.com
```

Displays the returned DNS answer in a short format.

```bash
dig google.com A
```

Queries the IPv4 address record.

```bash
dig google.com AAAA
```

Queries the IPv6 address record.

```bash
dig google.com MX
```

Queries mail server records.

### B. DNS Lookup Using nslookup

```bash
nslookup google.com
```

Displays the DNS resolver and the IP address returned.

```bash
nslookup -type=MX google.com
```

Queries mail server records.

### C. HTTP/HTTPS Inspection Using curl

```bash
curl -v https://google.com
```

Displays detailed connection information, including DNS resolution, connection establishment, TLS details and HTTP request/response information.

Important symbols in verbose output:

| Symbol | Meaning |
|---|---|
| `*` | Connection and diagnostic information |
| `>` | Request sent by the client |
| `<` | Response received from the server |

Other useful commands:

```bash
curl -I https://google.com
```

Retrieves HTTP response headers using a HEAD request.

```bash
curl -IL https://google.com
```

Follows redirects and displays response headers.

```bash
curl -o /dev/null -s -w "%{http_code}\n" https://google.com
```

Displays only the HTTP status code.

### D. Inspect Listening Ports

```bash
ss -tuln
```

Displays listening TCP and UDP sockets.

```bash
sudo ss -tulpn
```

Displays listening sockets along with process information when available.

Important options:

- `-t`: TCP sockets.
- `-u`: UDP sockets.
- `-l`: Listening sockets.
- `-n`: Numeric addresses and port numbers.
- `-p`: Process information.

## 7. How DNS, TCP, TLS and HTTP Work Together

When a user visits:

`https://google.com`

The communication generally follows these steps:

1. DNS resolves `google.com` into an IP address.
2. The client establishes a TCP connection to port 443 for conventional HTTPS.
3. The client and server perform a TLS handshake.
4. The client sends an HTTP request through the encrypted connection.
5. The server returns an HTTP response, such as `200 OK`.

Note: HTTP/3 uses QUIC over UDP rather than TCP.

## 8. Key Learnings

1. DNS translates domain names into IP addresses.
2. A records map domains to IPv4 addresses.
3. AAAA records map domains to IPv6 addresses.
4. HTTP is an application-layer protocol.
5. HTTPS protects HTTP communication using TLS.
6. TCP provides reliable and ordered data delivery.
7. UDP is connectionless and has lower protocol overhead.
8. Port numbers identify application or service endpoints.
9. Port 22 is commonly used by SSH.
10. Port 53 is used by DNS.
11. Port 80 is commonly used by HTTP.
12. Port 443 is commonly used by HTTPS.
13. `dig` and `nslookup` are used for DNS troubleshooting.
14. `curl -v` helps inspect website connection and HTTP details.
15. `ss -tuln` helps inspect listening network ports.

## 9. Practical Applications in DevOps

- DNS configuration for domains and cloud applications.
- Configuring HTTP and HTTPS services.
- Troubleshooting website connectivity.
- Understanding TCP and UDP communication.
- Configuring firewall rules and security groups.
- Checking whether application ports are listening.
- Debugging application and API communication.
- Managing secure communication between servers.

