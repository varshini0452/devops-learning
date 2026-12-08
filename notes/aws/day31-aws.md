# Day 31 – AWS EC2: Instances, AMIs, Key Pairs & Security Groups

**Date:** 2 December 2026 

**GitHub Upload Date:** 8 December 2026

## 1. What is Amazon EC2?

EC2 stands for **Elastic Compute Cloud**.

- EC2 is an AWS service that provides virtual servers called instances.
- An EC2 instance works like a computer hosted in an AWS data center.
- It can run operating systems, applications, scripts and services.
- EC2 is commonly used for application hosting, Linux administration, testing and deployment.

### Why use EC2?

- Run websites and applications.
- Host backend services and APIs.
- Execute automation scripts.
- Practice Linux administration remotely.
- Deploy DevOps tools and applications.
- Create temporary testing environments.

## 2. EC2 Instances

An **EC2 instance** is a virtual machine running in AWS.

When launching an instance, we configure:

- AMI – operating system image.
- Instance type – CPU and memory capacity.
- Key pair – secure authentication for SSH.
- Security group – controls network traffic.
- Storage – disk space attached to the instance.
- Region and Availability Zone – where the instance runs.

### Instance Types

Instance types determine the computing resources available.

Examples:

- `t3.micro` – small general-purpose instance.
- `t3.small` – general-purpose instance with more resources.
- `m` family – general-purpose workloads.
- `c` family – compute-intensive workloads.
- `r` family – memory-intensive workloads.

**Important:** Free Tier eligibility depends on the AWS account, current offer, region, instance type and usage limits. Always check the pricing and eligibility before launching an instance.

## 3. What is an AMI?

AMI stands for **Amazon Machine Image**.

- An AMI is a template used to launch EC2 instances.
- It contains the operating system and information required to create an instance.
- It can include preconfigured software and settings.

Examples:

- Ubuntu Server
- Amazon Linux
- Windows Server

### AMI vs EC2 Instance

- AMI = Template used to create a virtual machine.
- EC2 Instance = Virtual machine created from that template.

Example:

1. Select an Ubuntu AMI.
2. Choose an instance type.
3. Configure storage and networking.
4. Launch the instance.

AWS creates an Ubuntu virtual machine using the selected AMI.

## 4. What is a Key Pair?

A key pair is used for secure authentication when connecting to an EC2 instance through SSH.

It consists of two keys:

| Key | Purpose |
|---|---|
| Public Key | Stored on the EC2 instance |
| Private Key | Kept securely on the local computer |

### Private Key File

When creating a key pair, AWS allows us to download a private key file.

Example:

`day31-ec2-key.pem`

Set restrictive permissions before using it:

```bash
chmod 400 day31-ec2-key.pem
```

### SSH Connection

Example:

```bash
ssh -i day31-ec2-key.pem ubuntu@PUBLIC_IP
```

Explanation:

- `ssh` – starts a secure remote connection.
- `-i` – specifies the private key file.
- `day31-ec2-key.pem` – private key.
- `ubuntu` – default username for many Ubuntu AMIs.
- `PUBLIC_IP` – public IP address of the EC2 instance.

For Amazon Linux, the default username is commonly `ec2-user`.

### Key Pair Security

- Never share private keys.
- Never upload `.pem` files to GitHub.
- Never hardcode private keys in scripts.
- Store private keys securely.
- If a private key is exposed, treat it as compromised and replace the access mechanism.

## 5. What is a Security Group?

A security group is a virtual firewall associated with an EC2 instance's network interface.

It controls:

- Inbound traffic – incoming connections.
- Outbound traffic – outgoing connections.

### Inbound Rules

Inbound rules control which traffic can reach the instance.

| Type | Port | Purpose |
|---|---|---|
| SSH | 22 | Remote Linux login |
| HTTP | 80 | Website traffic |
| HTTPS | 443 | Secure website traffic |

For today's practical exercise, SSH port 22 is required.

### Outbound Rules

Outbound rules control traffic initiated from the instance to external destinations.

For example, an EC2 instance may need outbound access to download software updates.

### SSH Source Configuration

When configuring an SSH inbound rule:

- My IP – allows connections from the current public IP address.
- Anywhere (`0.0.0.0/0`) – allows SSH connection attempts from any IPv4 address.

**Best Practice:** Use My IP for personal practice instead of exposing SSH to the entire internet.

Security groups are stateful, meaning response traffic for an allowed connection is automatically permitted.

## 6. How EC2 Components Work Together

To launch an Ubuntu EC2 instance:

1. Select an Ubuntu AMI.
2. Choose an instance type.
3. Create or select a key pair.
4. Configure a security group to allow SSH from your IP.
5. Configure storage.
6. Launch the instance.
7. Obtain its public IP address.
8. Connect using SSH and the private key.

### Component Summary

| Component | Purpose |
|---|---|
| AMI | Defines the machine image |
| EC2 Instance | Virtual server |
| Instance Type | Defines CPU and memory capacity |
| Key Pair | Provides SSH authentication |
| Public Key | Stored on the server |
| Private Key | Kept securely on the local computer |
| Security Group | Controls network access |
| SSH | Secure remote login protocol |

## 7. Practical: Launch an EC2 Instance and Connect Using SSH

### Step 1: Open EC2

1. Sign in to the AWS Management Console.
2. Search for EC2.
3. Open the EC2 dashboard.
4. Select a Region, such as Mumbai (`ap-south-1`).

### Step 2: Launch an Instance

1. Click Launch Instance.
2. Enter the name: `day31-linux-server`.
3. Select Ubuntu Server or Amazon Linux.
4. Check that the AMI is eligible under your account's current offer.
5. Select an eligible instance type.
6. Create a new key pair named `day31-ec2-key`.
7. Select `.pem` format and download the private key.

### Step 3: Configure Security Group

Under Network Settings:

- Allow SSH traffic.
- Set the source to My IP.
- Avoid allowing SSH from Anywhere (`0.0.0.0/0`).

### Step 4: Configure Storage and Launch

1. Review the storage configuration.
2. Check instance eligibility and estimated costs.
3. Review all settings.
4. Click Launch Instance.
5. Wait until the instance reaches the Running state and status checks pass.

### Step 5: Connect Using SSH

Open the local Linux terminal.

Navigate to the folder containing the private key:

```bash
cd ~/Downloads
```

Set permissions:

```bash
chmod 400 day31-ec2-key.pem
```

Connect:

```bash
ssh -i day31-ec2-key.pem ubuntu@PUBLIC_IP
```

Replace `PUBLIC_IP` with the actual public IP address of the instance.

### Step 6: Verify the Connection

After connecting, execute:

```bash
whoami
hostname
pwd
uname -a
uptime
```

Create a practice file:

```bash
touch ec2-practice.txt
ls -l
```

These commands execute on the remote EC2 server, not on the local computer.

## 8. Stop vs Terminate an EC2 Instance

Stopping and terminating an instance are different operations.

| Stop | Terminate |
|---|---|
| Temporarily powers off the instance | Permanently deletes the instance |
| Can generally be started again | Cannot be restarted |
| Attached EBS storage is retained | Root storage may be deleted depending on configuration |
| Storage charges may continue | Retained resources may still incur charges |

### Stop an Instance

1. Open the EC2 Console.
2. Select Instances.
3. Select `day31-linux-server`.
4. Choose Instance State → Stop Instance.
5. Confirm the action.
6. Wait until the state becomes Stopped.

**Important:**

- Stopping an instance does not automatically delete its EBS volumes.
- EBS storage may continue to incur charges.
- Public IPv4 addresses can have separate charges.
- Check billing and clean up resources that are no longer required.

For today's exercise, stop the instance instead of terminating it.

## 9. Common SSH Errors

| Error | Possible Reason |
|---|---|
| `Permission denied (publickey)` | Incorrect private key or username |
| `Connection timed out` | Security group rule or network issue |
| `UNPROTECTED PRIVATE KEY FILE` | Private key permissions are too open |
| `Could not resolve hostname` | Incorrect IP address or DNS name |
| Instance not reachable | Instance may not be running or status checks may not have passed |

## 10. AWS Security Best Practices

- Restrict SSH access to your own IP address.
- Never expose private keys.
- Never upload `.pem` files to GitHub.
- Use only the network ports required by the application.
- Check AWS pricing before launching resources.
- Stop unused instances.
- Delete unused resources when they are no longer needed.
- Monitor AWS billing and usage.

## 11. Important Concepts Summary

| Concept | Meaning |
|---|---|
| EC2 | Elastic Compute Cloud |
| Instance | Virtual machine in AWS |
| AMI | Template used to launch an instance |
| Instance Type | Defines compute capacity |
| Key Pair | SSH authentication credentials |
| Public Key | Stored on the EC2 instance |
| Private Key | Used securely by the client |
| Security Group | Virtual firewall |
| SSH | Secure Shell |
| Port 22 | Default SSH port |
| Stop | Temporarily power off an instance |
| Terminate | Delete an instance |

## 12. Key Learnings

- Amazon EC2 provides virtual servers in the cloud.
- AMIs are templates used to launch instances.
- Instance types determine CPU and memory resources.
- Key pairs provide secure SSH authentication.
- Private keys must never be shared or committed to GitHub.
- Security groups control inbound and outbound network traffic.
- SSH commonly uses port 22.
- Stopping an instance preserves it for later use, while terminating deletes it.
- AWS resources can continue to incur charges even when an instance is stopped.

