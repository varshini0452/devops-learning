# Day 33 — VPC Networking

**Scheduled date:** 4 December 2026
**Catch-up date:** 14 December 2026
**Status:** Local network configuration inspected.

## Objective

Inspect the VPC, subnets, route tables, Internet Gateway, security groups, and network ACLs.

## Findings

### VPC

`describe-vpcs` returned a default VPC:

- VPC ID: `vpc-fb39587624bc3ffaa`
- CIDR: `172.31.0.0/16`
- State: `available`
- Default VPC: `true`

### Subnets

`describe-subnets` returned multiple subnets. One inspected subnet had:

- Subnet ID: `subnet-247a7269ece63bb99`
- VPC ID: `vpc-fb39587624bc3ffaa`
- CIDR: `172.31.32.0/20`
- Availability Zone: `us-east-1c`
- `MapPublicIpOnLaunch`: `true`

Assigning a public IP on launch does not, by itself, make a subnet public. Routing must also provide a path to an Internet Gateway.

### Route table

`describe-route-tables` returned the VPC's main route table:

- Route table ID: `rtb-c62faea6b69232e8a`
- VPC ID: `vpc-fb39587624bc3ffaa`
- Local route: `172.31.0.0/16` → `local`
- Default route: `0.0.0.0/0` → `igw-35c8539bd76935e99`

A query filtering by explicit subnet association returned an empty list. This did not prove the subnet lacked a route table: the returned route table was marked as the **main** route table, which applies by default to subnets without an explicit association.

### Internet Gateway

`describe-internet-gateways` returned:

- Internet Gateway ID: `igw-35c8539bd76935e99`
- Attached VPC: `vpc-fb39587624bc3ffaa`
- Attachment state: `available`

### Security group

The default security group was:

- Group ID: `sg-61ea97da557c3e318`
- VPC ID: `vpc-fb39587624bc3ffaa`
- Inbound permissions: none shown
- Egress: all protocols to `0.0.0.0/0`

No inbound rules means this group does not allow inbound connections by itself.

### Network ACL

`describe-network-acls` showed a network ACL associated with the listed subnets. The returned entries included allow and deny rules. NACLs apply at the subnet boundary and are stateless; security groups apply to network interfaces/instances and are stateful.

## Architecture summary

```text
Internet
   |
Internet Gateway
   |
VPC: 172.31.0.0/16
   |
Main route table
   |-- 172.31.0.0/16 -> local
   |-- 0.0.0.0/0 -> Internet Gateway
   |
Subnet: 172.31.32.0/20
   |
Security group + Network ACL
   |
Workload (not a real reachable VM in this Floci exercise)
```

## Commands used

```bash
aws --profile floci --endpoint-url http://localhost:4566 ec2 describe-vpcs
aws --profile floci --endpoint-url http://localhost:4566 ec2 describe-subnets
aws --profile floci --endpoint-url http://localhost:4566 ec2 describe-route-tables
aws --profile floci --endpoint-url http://localhost:4566 ec2 describe-security-groups
aws --profile floci --endpoint-url http://localhost:4566 ec2 describe-internet-gateways
aws --profile floci --endpoint-url http://localhost:4566 ec2 describe-network-acls
```

## Caveat

These are Floci's simulated API responses. They demonstrate how to inspect network resources but do not prove real AWS packet flow or internet reachability.
