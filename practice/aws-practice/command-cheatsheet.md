# AWS Practice — Command Cheat Sheet (Days 29–34)

This sheet is a quick reference for the AWS CLI commands practised during Days 29–34.

**Command pattern**

```bash
aws [options] SERVICE OPERATION [parameters]
```

- `aws`: AWS command-line tool.
- `--profile`: selects saved credentials.
- `--region`: selects the AWS region.
- `SERVICE`: the AWS service, such as `s3`, `ec2`, `iam`, or `cloudwatch`.
- `OPERATION`: what you want the service to do.

For local Floci practice, prepend:

```bash
--profile floci --endpoint-url http://localhost:4566
```

This sends commands to the local emulator, not real AWS.

---

## Day 29 — Account security

Check which identity is being used:

```bash
aws sts get-caller-identity
```

Remember:
- Root user: original account identity; protect it.
- MFA: adds another authentication factor.
- AWS Budget: monitors spending and sends alerts; it is not automatically a spending cap.

## Day 30 — IAM

List IAM users:

```bash
aws iam list-users
```

Create a user:

```bash
aws iam create-user --user-name USER_NAME
```

List customer-managed policies:

```bash
aws iam list-policies --scope Local
```

List policies attached to a user:

```bash
aws iam list-attached-user-policies --user-name USER_NAME
```

List a user's access keys (metadata only):

```bash
aws iam list-access-keys --user-name USER_NAME
```

Remember:
- IAM user = identity.
- IAM policy = permissions.
- Access key = credential for programmatic access.
- Least privilege = only the permissions required.
- Never share or commit secret access keys.

## Day 31 — EC2

List instances:

```bash
aws ec2 describe-instances
```

List key pairs:

```bash
aws ec2 describe-key-pairs
```

Launch an instance (replace placeholders with valid values):

```bash
aws ec2 run-instances \
  --image-id AMI_ID \
  --instance-type t2.micro \
  --key-name KEY_NAME \
  --min-count 1 \
  --max-count 1
```

Stop an instance:

```bash
aws ec2 stop-instances --instance-ids INSTANCE_ID
```

Terminate an instance:

```bash
aws ec2 terminate-instances --instance-ids INSTANCE_ID
```

Remember:
- AMI = machine image/template.
- Instance type = compute capacity.
- Key pair = SSH authentication material.
- Stop = shut down but retain the instance.
- Terminate = permanently remove the instance.

## Day 32 — S3

List buckets:

```bash
aws s3 ls
```

Create a bucket:

```bash
aws s3 mb s3://BUCKET_NAME
```

Upload a file:

```bash
aws s3 cp LOCAL_FILE s3://BUCKET_NAME/
```

List objects:

```bash
aws s3 ls s3://BUCKET_NAME/
```

Download an object:

```bash
aws s3 cp s3://BUCKET_NAME/OBJECT_NAME LOCAL_DESTINATION
```

Delete an object:

```bash
aws s3 rm s3://BUCKET_NAME/OBJECT_NAME
```

Remember:
- `mb` = make bucket.
- `ls` = list.
- `cp` = copy/upload/download.
- `rm` = remove.
- Bucket = container; object = stored file.

**Memory pattern:** `Create → List → Upload → Verify → Download → Read`.

## Day 33 — VPC networking

List VPCs:

```bash
aws ec2 describe-vpcs
```

List subnets:

```bash
aws ec2 describe-subnets
```

List route tables:

```bash
aws ec2 describe-route-tables
```

List Internet Gateways:

```bash
aws ec2 describe-internet-gateways
```

List Security Groups:

```bash
aws ec2 describe-security-groups
```

List Network ACLs:

```bash
aws ec2 describe-network-acls
```

Remember:
- VPC = isolated network.
- CIDR = IP range.
- Subnet = smaller network inside a VPC.
- Route table = traffic destination rules.
- Internet Gateway = VPC internet connectivity.
- Security Group = stateful firewall.
- Network ACL = stateless subnet-level firewall.

## Day 34 — CloudWatch

Publish a metric:

```bash
aws cloudwatch put-metric-data \
  --namespace DevOpsPractice \
  --metric-name CPUUtilization \
  --value 45 \
  --unit Percent
```

List metrics:

```bash
aws cloudwatch list-metrics \
  --namespace DevOpsPractice
```

Create an alarm:

```bash
aws cloudwatch put-metric-alarm \
  --alarm-name DevOps-CPU-High \
  --namespace DevOpsPractice \
  --metric-name CPUUtilization \
  --statistic Average \
  --period 60 \
  --threshold 80 \
  --comparison-operator GreaterThanThreshold \
  --evaluation-periods 1
```

Inspect an alarm:

```bash
aws cloudwatch describe-alarms \
  --alarm-names DevOps-CPU-High
```

Remember:
- `put-metric-data` = publish measurement.
- `list-metrics` = discover measurements.
- `put-metric-alarm` = create monitoring condition.
- `describe-alarms` = inspect alarm configuration/state.
- SNS integration is needed for notifications through an SNS topic.

**Memory pattern:** `Publish → List → Alarm → Inspect → Notify`.

---

## Five-minute revision method

1. Read the purpose of a command.
2. Cover the command and try to recall its structure.
3. Write it from memory.
4. Compare it with this sheet.
5. Repeat the commands you missed tomorrow.

Do not memorise placeholder values such as bucket names or instance IDs. Learn the command structure and what each option controls.

**Safety:** Check the AWS profile and region before running commands that create, modify, or delete real resources. A local Floci endpoint is not real AWS.
