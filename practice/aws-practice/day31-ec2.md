# Day 31 — EC2 Instance Lifecycle and SSH

**Scheduled date:** 2 December 2026
**Catch-up date:** 14 December 2026
**Status:** Local EC2 lifecycle tested; real EC2 SSH not reproduced.

## Objective

Inspect available images, create a simulated key pair, launch an instance, inspect its state, stop it, and understand SSH prerequisites.

## Practical work

The initial instance inventory was empty. Simulated AMIs were listed, including `ami-0abcdef1234567890` (reported as Amazon Linux 2).

A simulated key pair named `devops-practice-key` was created. Its private key material was exposed during the practice conversation, so it was treated as compromised and deleted during cleanup. No private key material is included in this note.

The instance was launched:

```bash
aws --profile floci --endpoint-url http://localhost:4566 ec2 run-instances   --image-id ami-0abcdef1234567890   --instance-type t2.micro   --key-name devops-practice-key   --count 1
```

Instance ID:

```text
i-acaebb7126635446b
```

It was inspected with:

```bash
aws --profile floci --endpoint-url http://localhost:4566 ec2 describe-instances   --query 'Reservations[].Instances[].[InstanceId,State.Name]'   --output table
```

The instance reached `running`, was stopped, and was later terminated. The final state query returned `terminated`.

The public-IP query returned `None`:

```bash
aws --profile floci --endpoint-url http://localhost:4566 ec2 describe-instances   --instance-ids i-acaebb7126635446b   --query 'Reservations[].Instances[].[InstanceId,State.Name,PublicIpAddress]'   --output table
```

## SSH lesson

An SSH command such as:

```bash
ssh -i path/to/key.pem ec2-user@PUBLIC_IP
```

requires:

- A real, running VM with a reachable address.
- The correct private key file locally.
- SSH/network access permitted by the instance's security group and network configuration.
- The correct login user for the chosen AMI.

Floci returned no public IP and did not provide a real guest operating system for this instance. Therefore, an SSH session to this simulated EC2 instance was not possible. The local SSH attempts failed because the key file was not present in the current directory and no valid public IP/hostname existed.

## Stop vs terminate

- **Stop:** Shuts down an instance while retaining it for a possible later start; storage and other charges can differ in real AWS.
- **Terminate:** Permanently ends the instance. It cannot be restarted.

## Cleanup

The instance was confirmed `terminated`. The simulated key pair was deleted, and `ec2 describe-key-pairs` returned an empty list.

Do not interpret this emulator exercise as a real EC2 launch or SSH validation.
