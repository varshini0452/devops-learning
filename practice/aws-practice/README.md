# AWS Practice — Days 29–34

These notes document the local AWS practice sessions completed with **Floci** through the AWS CLI.

> **Environment caveat:** Floci is a local AWS emulator. Successful CLI calls here do not prove identical behavior in real AWS. Real account creation, root MFA, billing alerts, genuine EC2 networking/SSH, and full AWS IAM enforcement were not validated.

## Progress

| Day | Topic | Status | Evidence / caveat |
|---|---|---|---|
| [Day 29](day29-account-security.md) | Account security and billing | Partial | Local STS identity checked. No real AWS account, root MFA, or billing alert configured. |
| [Day 30](day30-iam.md) | IAM users and policies | Partial | User and policy created; S3 read worked. Read-only write-denial test unexpectedly allowed upload. |
| [Day 31](day31-ec2.md) | EC2 lifecycle and SSH | Local lifecycle tested | Instance launched, stopped, inspected, and terminated. No real public IP or SSH session. |
| [Day 32](day32-s3.md) | S3 bucket and objects | Tested locally | Bucket created, objects uploaded, and an object downloaded and read. |
| [Day 33](day33-vpc.md) | VPC networking | Inspected locally | VPC, subnet, route table, IGW, security group, and NACL inspected. |
| [Day 34](day34-cloudwatch-cleanup.md) | CloudWatch and cleanup | Tested locally | Custom metric and alarm created; EC2 and exposed practice credentials/key pair cleaned up. |

## Environment

- OS: Ubuntu 22.04 under WSL2
- AWS CLI: v2.43.7 (reported during practice)
- Local emulator: Floci 2.6.0 in Docker
- Local endpoint: `http://localhost:4566`
- CLI profile: `floci` for emulator administration; `trainee` was used for the IAM access test
- Region: `us-east-1`

Example command pattern:

```bash
aws --profile floci --endpoint-url http://localhost:4566 <service> <operation>
```

## Important lessons and unresolved items

1. The IAM policy was intended to be read-only, but an upload using the `trainee` profile succeeded. Do not claim write-denial enforcement was verified.
2. The simulated EC2 instance returned `PublicIpAddress: None`. It was not a real cloud VM, so SSH to it was not possible.
3. A main route table can apply to a subnet without an explicit subnet association entry. The subnet-filtered route-table query returned an empty list, but the main route table was present.
4. The CloudWatch alarm had no alarm actions configured. It demonstrated threshold configuration, not notification delivery.
5. Real AWS account security, billing, networking, and cost behavior remain untested.

## Safety

- Do not commit access keys, secret keys, private keys, `.pem` files, or local AWS credential files.
- The simulated IAM access key and EC2 key pair used during this practice were deleted and verified absent.
- Review each note before committing it to GitHub.
