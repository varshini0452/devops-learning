# Day 29 – AWS Cloud Basics, Account Security & Billing

**Date:** 30 November 2026

**Github Upload Date:** 7 December 2026

**Goal:** Understand cloud computing, AWS Regions and Availability Zones, and learn how to secure an AWS account using MFA, budgets and billing alerts.

## 1. Cloud Computing Basics

Cloud computing means accessing computing resources such as servers, storage, databases and networking over the internet instead of purchasing and maintaining physical infrastructure.

### Why use Cloud Computing?

- **Scalability:** Increase or decrease resources based on demand.
- **Cost flexibility:** Pay according to resource usage.
- **Availability:** Deploy applications across different locations.
- **Speed:** Create infrastructure quickly.
- **Managed services:** Cloud providers manage the underlying physical infrastructure.

### Common Cloud Services

| Resource | Purpose | AWS Example |
|---|---|---|
| Compute | Runs applications | EC2 |
| Storage | Stores files and objects | S3 |
| Database | Stores application data | RDS |
| Networking | Connects resources | VPC |
| Monitoring | Monitors system health | CloudWatch |
| Access Management | Controls permissions | IAM |

### Cloud Service Models

| Model | Meaning | Example |
|---|---|---|
| IaaS | Infrastructure as a Service | AWS EC2 |
| PaaS | Platform as a Service | AWS Elastic Beanstalk |
| SaaS | Software as a Service | Gmail |

**Remember:**
- IaaS – Rent infrastructure.
- PaaS – Deploy applications on a managed platform.
- SaaS – Use ready-made software.

## 2. AWS Regions and Availability Zones

### What is AWS?

Amazon Web Services (AWS) is a cloud computing platform that provides services such as virtual machines, storage, databases, networking and monitoring.

### AWS Region

A Region is a separate geographical area where AWS operates its cloud infrastructure.

Examples:

| Region | Region Code |
|---|---|
| Mumbai | ap-south-1 |
| Hyderabad | ap-south-2 |
| Singapore | ap-southeast-1 |
| Ireland | eu-west-1 |

Reasons for using different Regions:

- Reduce latency for users.
- Meet geographical and regulatory requirements.
- Support disaster recovery.
- Deploy applications in different geographical locations.

### Availability Zone (AZ)

An Availability Zone is an isolated location within an AWS Region, consisting of one or more data centers.

A Region contains multiple Availability Zones.

Benefits of multiple AZs:

- Improve application availability.
- Reduce the impact of an individual AZ failure.
- Support fault-tolerant application architecture.

**Remember:**

- Region = Geographical area.
- Availability Zone = Isolated infrastructure location within a Region.
- Deploying across multiple AZs can improve resilience, but requires proper application configuration.

## 3. AWS Account and IAM

### What is an AWS Account?

An AWS account is the main boundary for managing AWS resources, access and billing.

The AWS Management Console provides a web interface to create and manage AWS services.

### Root User

The root user is the original identity created when an AWS account is registered.

It has extensive privileges across the account.

**Security practices:**

- Enable MFA on the root user.
- Avoid using root for everyday activities.
- Protect root login credentials.
- Use other identities for regular work.

### What is IAM?

IAM stands for Identity and Access Management.

It controls who can access AWS resources and what actions they can perform.

Example:

| Identity | Permission |
|---|---|
| Developer | Access EC2 resources |
| Administrator | Manage multiple AWS services |

**Least Privilege Principle:** Give users only the permissions required to perform their tasks.

## 4. Multi-Factor Authentication (MFA)

MFA stands for Multi-Factor Authentication.

It adds another authentication factor to the login process beyond the password.

Example:

1. Enter AWS username or email and password.
2. AWS requests an MFA code.
3. Open the authenticator app.
4. Enter the current code.
5. Access is granted if authentication succeeds.

Examples of MFA methods:

- Authenticator applications.
- Security keys.
- Other supported authentication devices.

**Why is MFA important?**

If someone obtains your password, MFA makes unauthorized account access more difficult.

**Important:** Enable MFA on the root user immediately after creating the AWS account.

## 5. AWS Billing and Budgets

AWS charges customers based on the services used and their pricing.

Examples of potentially billable resources:

- EC2 instances.
- S3 storage.
- Databases.
- Data transfer.
- Other AWS services.

### What is AWS Billing?

AWS Billing and Cost Management helps users view:

- Current charges.
- Previous invoices.
- Service-wise spending.
- Payment information.

### What is AWS Budgets?

AWS Budgets allows users to define spending or usage targets and monitor them.

Example:

- Monthly budget: $5.
- Actual spending alert: 50%.
- Actual spending alert: 80%.
- Forecasted spending alert: 100%.

AWS can send notifications when configured thresholds are reached.

**Important:** An AWS Budget is not a hard spending limit. It does not automatically stop resources or prevent additional charges.

## 6. Billing Alerts

Billing alerts notify users when AWS spending reaches a configured threshold.

Two useful approaches:

| Feature | Purpose |
|---|---|
| AWS Budgets notifications | Alert when actual or forecasted costs reach configured thresholds |
| CloudWatch billing alarm | Alert when estimated billing charges cross a configured amount |

### AWS Budget Notification

Basic setup:

1. Open Billing and Cost Management.
2. Navigate to Budgets.
3. Select Create budget.
4. Choose a cost budget.
5. Set a monthly budget amount.
6. Configure actual or forecasted alert thresholds.
7. Add an email notification recipient.
8. Create the budget and verify notifications.

### CloudWatch Billing Alarm

Basic setup:

1. Enable billing alerts in Billing preferences.
2. Open CloudWatch in the US East (N. Virginia) Region (`us-east-1`).
3. Navigate to Alarms.
4. Create a billing alarm using the estimated charges metric.
5. Set a threshold.
6. Configure an SNS email notification.
7. Confirm the notification subscription.

**Remember:** Billing alerts and budgets notify you; they do not automatically prevent charges. Billing data and notifications can also be delayed.

## 7. AWS Account Setup Checklist

Recommended order for a new learning account:

1. Create an AWS account.
2. Enable MFA on the root user.
3. Configure a monthly AWS Budget.
4. Configure billing notifications.
5. Verify the notification email.
6. Review billing information before creating resources.

### Important Security Practices

- Never share AWS passwords or MFA codes.
- Avoid using the root user for everyday activities.
- Follow the least privilege principle.
- Check service pricing before launching resources.
- Stop or delete resources when they are no longer needed.
- Monitor AWS spending regularly.

## 8. Important Concepts Summary

| Concept | Meaning |
|---|---|
| Cloud Computing | Accessing computing resources over the internet |
| AWS | Amazon Web Services |
| Region | Geographical AWS infrastructure area |
| Availability Zone | Isolated location within a Region |
| EC2 | Virtual compute service |
| S3 | Object storage service |
| IAM | Identity and Access Management |
| Root User | Original AWS account identity |
| MFA | Additional authentication factor |
| Least Privilege | Grant only necessary permissions |
| AWS Budgets | Tracks spending against configured targets |
| Billing Alert | Notifies users about billing thresholds |
| CloudWatch | Monitoring and alerting service |
| SNS | Notification service used to deliver alerts |

## 9. Key Learnings

- Cloud computing provides computing resources over the internet.
- AWS provides services for compute, storage, networking and monitoring.
- An AWS Region contains multiple Availability Zones.
- Deploying across multiple AZs can improve application resilience.
- IAM manages identities and permissions.
- MFA adds another layer of account security.
- The root user should not be used for everyday activities.
- AWS Budgets tracks spending against configured targets.
- Billing alerts notify users when configured cost thresholds are reached.
- Budgets and alerts do not automatically stop AWS resources.
- Account security and cost monitoring should be configured before experimenting with AWS resources.
