# Day 33 – AWS VPC: Subnets, Route Tables & Internet Gateway

**Date:** 4 December 2026

**GitHub Upload Date:** 11 December 2026

## 1. What is Amazon VPC?

VPC stands for **Virtual Private Cloud**.

Amazon VPC is an AWS service that allows us to create a logically isolated virtual network inside AWS.

It provides a network environment where we can launch resources such as:

- EC2 instances.
- Databases.
- Load balancers.
- Application servers.
- Other AWS resources.

A VPC allows us to control important networking configurations such as:

- IP address ranges.
- Subnets.
- Route tables.
- Internet connectivity.
- Network access and security.

### Why do we need a VPC?

When we launch an EC2 instance, it needs:

- An IP address.
- A network to communicate with other resources.
- Routes to reach other networks.
- Internet connectivity, if required.

A VPC provides the network environment for these resources.

### Default VPC vs Custom VPC

| Default VPC | Custom VPC |
|---|---|
| Generally created automatically in AWS Regions when default networking is provided | Created manually |
| Comes with default networking resources | Network configuration is controlled by us |
| Useful for basic learning and quick instance launches | Useful for customized network architectures |

**Important:**

- A VPC belongs to one AWS Region.
- A VPC can contain multiple subnets.
- Each subnet belongs to one Availability Zone.

## 2. What is CIDR?

CIDR stands for **Classless Inter-Domain Routing**.

CIDR notation represents an IP address range.

Example:

```text
10.0.0.0/16
```

Explanation:

- `10.0.0.0` represents the network address.
- `/16` represents the number of bits used for the network portion.
- The remaining bits represent the host portion.

### Common CIDR examples

| CIDR | Total IPv4 Addresses |
|---|---:|
| `10.0.0.0/16` | 65,536 |
| `10.0.1.0/24` | 256 |
| `10.0.1.0/25` | 128 |
| `10.0.1.0/26` | 64 |

**Important AWS point:**

AWS reserves five IPv4 addresses in every subnet.

For example:

A `/24` subnet contains 256 total IPv4 addresses, but only 251 are available for resources.

**Remember:** CIDR defines the IP address range of a network.

## 3. What are Subnets?

A **subnet** is a smaller network created inside a VPC.

It divides the VPC's IP address range into smaller network segments.

Example:

```text
VPC: 10.0.0.0/16
│
├── Public Subnet: 10.0.1.0/24
│
├── Private Subnet: 10.0.2.0/24
│
└── Private Subnet: 10.0.3.0/24
```

Each subnet has its own IP address range.

### Why use Subnets?

Subnets help separate resources based on their purpose.

Examples:

- Public subnet: Web servers that need direct internet connectivity.
- Private subnet: Application servers that should not accept direct internet connections.
- Private subnet: Databases that should not be directly accessible from the internet.

### Public Subnet

A public subnet is a subnet whose associated route table has a route to an Internet Gateway.

Example:

```text
Destination: 0.0.0.0/0
Target: Internet Gateway
```

Common resources:

- Internet-facing web servers.
- Public load balancers.
- NAT Gateways.

### Private Subnet

A private subnet does not have a direct route to an Internet Gateway.

Common resources:

- Application servers.
- Databases.
- Internal services.

A private subnet can still have outbound internet access through a NAT Gateway, if configured.

### Public vs Private Subnet

| Public Subnet | Private Subnet |
|---|---|
| Has a route to an Internet Gateway | Does not have a direct route to an Internet Gateway |
| Can host internet-facing resources | Commonly hosts internal resources |
| Resources may have public IP addresses | Resources generally use private IP addresses |
| Direct internet connectivity is possible when other requirements are met | Outbound internet access may use a NAT Gateway |

**Important:**

A subnet is not public simply because an EC2 instance has a public IP address.

Its route table must also contain a route to an Internet Gateway.

A public IP address, correct routing and appropriate security rules are all required for direct internet connectivity.

## 4. What is a Route Table?

A **route table** is a set of rules that determines where network traffic from a subnet should go.

Each route contains:

- **Destination:** The IP address range the traffic is trying to reach.
- **Target:** Where the traffic should be sent.

### Example Route Table

| Destination | Target | Purpose |
|---|---|---|
| `10.0.0.0/16` | local | Communication within the VPC |
| `0.0.0.0/0` | Internet Gateway | Internet-bound IPv4 traffic |

### A. Local Route

Every VPC route table has a local route for communication within the VPC CIDR range.

Example:

```text
Destination: 10.0.0.0/16
Target: local
```

This allows resources in different subnets of the same VPC to communicate using private IP addresses, subject to security controls.

### B. Default Route

Example:

```text
Destination: 0.0.0.0/0
Target: igw-xxxxxxxx
```

`0.0.0.0/0` represents all IPv4 destinations.

It is used as the default route when no more specific route matches the destination.

### Public Subnet Route Table

```text
Destination       Target
--------------------------------
10.0.0.0/16       local
0.0.0.0/0         igw-xxxxxxxx
```

This allows matching internet-bound traffic to be routed through the Internet Gateway.

### Private Subnet Route Table

```text
Destination       Target
--------------------------------
10.0.0.0/16       local
```

The private subnet does not have a direct route to an Internet Gateway.

### Important Route Table Points

- Route tables control network traffic paths.
- Every subnet is associated with a route table.
- If a subnet has no explicit route table association, it uses the VPC's main route table.
- One route table can be associated with multiple subnets.
- More specific routes take priority over less specific matching routes.

## 5. What is an Internet Gateway?

IGW stands for **Internet Gateway**.

An Internet Gateway is a VPC component that allows communication between resources in a VPC and the internet when the required routing, IP addressing and security configurations are in place.

### Purpose of an Internet Gateway

- Provides a target for internet-bound routes.
- Enables appropriately configured resources to communicate with the internet.
- Supports inbound and outbound internet communication when the required conditions are met.

### Important Points

1. An Internet Gateway must be attached to a VPC before it can be used.
2. A VPC can have only one attached Internet Gateway at a time.
3. An Internet Gateway alone does not automatically make every resource internet-accessible.
4. Route tables and security controls must be configured correctly.

### Requirements for EC2 Internet Access

For direct IPv4 internet connectivity, an EC2 instance generally needs:

- A public IPv4 address or Elastic IP.
- A subnet route table with a route to an Internet Gateway.
- Appropriate security group and network ACL rules.
- Correct operating system and application configuration.

**Remember:** A public IP alone does not guarantee internet connectivity.

## 6. How VPC, Subnets, Route Tables and IGW Work Together

Consider this example:

```text
                    INTERNET
                       |
                Internet Gateway
                       |
              Public Route Table
              0.0.0.0/0 -> IGW
                       |
       --------------------------------
       |                              |
   PUBLIC SUBNET                  PRIVATE SUBNET
   10.0.1.0/24                   10.0.2.0/24
       |                              |
   Web Server                    Application Server
   EC2 Instance                  EC2 Instance
```

VPC CIDR:

```text
10.0.0.0/16
```

### Example: Website Architecture

Suppose a user visits a website hosted on AWS.

1. The user's request reaches the public-facing web server.
2. The web server runs in a public subnet.
3. The web server communicates with the application server in a private subnet using private IP addresses.
4. The application server processes the request.
5. The response travels back through the appropriate network paths.

This architecture separates internet-facing resources from internal application resources.

**Key idea:** Public resources handle external communication, while private resources handle internal application processing.

## 7. What is a NAT Gateway?

NAT stands for **Network Address Translation**.

A NAT Gateway allows resources in a private subnet to initiate connections to external networks, such as the internet, without allowing unsolicited internet connections to be initiated directly to those private resources.

### Why do we need a NAT Gateway?

Imagine an EC2 instance running in a private subnet.

It needs to:

- Download software updates.
- Install packages.
- Access external repositories.
- Communicate with external services.

However, we don't want the instance to have direct inbound internet access.

A NAT Gateway provides a solution.

### NAT Gateway Architecture

```text
PRIVATE SUBNET
      |
  Route Table
      |
  NAT Gateway
      |
PUBLIC SUBNET
      |
Internet Gateway
      |
   INTERNET
```

### Important Points

- A NAT Gateway is generally deployed in a public subnet.
- It uses an Elastic IP address for public IPv4 internet access.
- Private subnet route tables can direct internet-bound traffic to the NAT Gateway.
- It allows private resources to initiate outbound connections.
- It does not allow unsolicited inbound internet connections to private instances.

### Internet Gateway vs NAT Gateway

| Internet Gateway | NAT Gateway |
|---|---|
| Provides a path between a VPC and the internet | Provides outbound internet connectivity for private resources |
| Used by public subnet routes | Used by private subnet routes |
| Supports appropriately configured inbound and outbound communication | Allows private resources to initiate outbound connections |
| Attached to a VPC | Deployed in a subnet |

## 8. Route Table vs Security Group

Both affect networking, but they perform different jobs.

| Route Table | Security Group |
|---|---|
| Determines where network traffic should go | Determines which traffic is allowed |
| Controls network paths | Acts as a virtual firewall |
| Uses destinations and targets | Uses inbound and outbound rules |
| Associated with subnets | Associated with network interfaces/resources |

Example:

An EC2 instance may have a route to the internet through an Internet Gateway, but its security group may not allow inbound SSH traffic.

The route exists, but the SSH connection is still blocked.

**Remember:**

- Route Table = Where should traffic go?
- Security Group = Is this traffic allowed?

Security groups are stateful, meaning response traffic for an allowed connection is automatically permitted.

## 9. Common Networking Mistakes

| Mistake | Correct Understanding |
|---|---|
| An EC2 instance with a public IP automatically has internet access | It also needs correct routing and security configuration |
| A subnet becomes public when an EC2 instance gets a public IP | Its route table needs a route to an Internet Gateway |
| An Internet Gateway makes every resource public | Resources need appropriate IP addressing, routes and security rules |
| Route tables control allowed ports | Security groups and network ACLs control traffic permissions |
| Private subnets cannot access the internet | They can initiate outbound connections through a NAT Gateway |
| A route table and security group do the same job | They perform different networking functions |

## 10. Important Concepts Summary

| Concept | Meaning |
|---|---|
| VPC | Logically isolated virtual network in AWS |
| CIDR | Defines an IP address range |
| Subnet | Smaller network inside a VPC |
| Public Subnet | Subnet with a route to an Internet Gateway |
| Private Subnet | Subnet without a direct route to an Internet Gateway |
| Route Table | Determines where network traffic goes |
| Local Route | Allows communication within the VPC CIDR |
| `0.0.0.0/0` | All IPv4 destinations |
| Internet Gateway | Provides a path between VPC and internet |
| NAT Gateway | Allows private resources to initiate outbound internet connections |
| Security Group | Stateful virtual firewall |

## 11. Key Learnings

- A VPC provides an isolated virtual network in AWS.
- CIDR defines the IP address range of a VPC or subnet.
- Subnets divide a VPC into smaller networks.
- Public subnets have a route to an Internet Gateway.
- Private subnets do not have a direct route to an Internet Gateway.
- Route tables determine where network traffic should go.
- Every VPC route table contains a local route.
- An Internet Gateway enables internet connectivity when correctly configured.
- A NAT Gateway allows private resources to initiate outbound internet connections.
- Security groups control permitted traffic, while route tables control traffic paths.
- A public IP alone does not guarantee internet connectivity.

