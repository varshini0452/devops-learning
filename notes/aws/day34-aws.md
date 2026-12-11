# Day 34 – AWS CloudWatch Basics & AWS CLI

**Date:** 5 December 2026 

**Github Upload Date:** 11 December 2026 

**Topics:** Amazon CloudWatch, CloudWatch Metrics, Logs, Alarms, AWS CLI

## 1. Amazon CloudWatch

Amazon CloudWatch is an AWS monitoring and observability service used to monitor AWS resources, applications, and infrastructure.

It collects and provides access to monitoring information such as:

- Metrics
- Logs
- Alarms

CloudWatch helps DevOps engineers monitor infrastructure performance, identify issues, and detect unusual activity.

**Example:** If an EC2 instance experiences high CPU utilization, CloudWatch can help identify the increase and notify an engineer through an alarm.

## 2. CloudWatch Metrics

Metrics are numerical measurements collected over time to monitor the performance and health of AWS resources.

Common EC2 metrics:

| Metric | Description |
|---|---|
| CPUUtilization | CPU usage percentage |
| NetworkIn | Incoming network traffic in bytes |
| NetworkOut | Outgoing network traffic in bytes |
| StatusCheckFailed | Indicates whether an EC2 status check is failing |

### Example

An EC2 instance may show the following CPU utilization:

- 10:00 – 25%
- 10:05 – 35%
- 10:10 – 48%
- 10:15 – 82%
- 10:20 – 94%

This increase may indicate that the instance is experiencing heavy workload.

CloudWatch metrics help identify performance trends and potential problems.

**Important:** EC2 provides standard metrics automatically, but some operating system-level metrics, such as memory utilization and filesystem usage, generally require the CloudWatch Agent.

## 3. CloudWatch Logs

CloudWatch Logs collects, stores, and provides access to application and system log data.

Logs help engineers understand what happened inside an application or system.

### Example

```text
2026-12-05 10:00:00 INFO Application started
2026-12-05 10:02:00 INFO User logged in
2026-12-05 10:04:00 ERROR Database connection failed
2026-12-05 10:05:00 ERROR Request timed out
```

### Important CloudWatch Logs Concepts

| Term | Description |
|---|---|
| Log Event | A single recorded event or message |
| Log Stream | A sequence of log events from a particular source |
| Log Group | A collection of related log streams |
| Retention | The duration for which logs are stored |

Example:

- Log Group: `/devops/application`
- Log Stream: `ec2-instance-01`
- Log Event: `Database connection failed`

Application and system logs can be sent to CloudWatch Logs using the CloudWatch Agent and appropriate permissions.

## 4. CloudWatch Alarms

CloudWatch Alarms monitor metrics and evaluate them against configured conditions.

When a metric crosses a configured threshold, the alarm changes its state.

### Example: High CPU Utilization

Suppose an EC2 instance should generate an alert when CPU utilization exceeds 80%.

Alarm configuration:

- Metric: `CPUUtilization`
- Condition: Greater than 80%
- Evaluation Period: 5 minutes
- Action: Send an SNS notification

### CloudWatch Alarm States

| State | Description |
|---|---|
| OK | The alarm condition is not currently met |
| ALARM | The configured alarm condition has been met |
| INSUFFICIENT_DATA | Not enough data is available to evaluate the alarm |

### CloudWatch Alarm Workflow

1. EC2 generates performance metrics.
2. CloudWatch collects the metrics.
3. CloudWatch evaluates the configured alarm condition.
4. If the condition is met, the alarm enters the ALARM state.
5. A configured action, such as an SNS notification, can alert the engineer.

**Important:** A CloudWatch alarm detects problems but does not automatically fix them. Automated recovery requires separately configured actions or automation.

## 5. AWS CLI (Command Line Interface)

AWS CLI stands for Amazon Web Services Command Line Interface.

It allows users to interact with AWS services and manage AWS resources through terminal commands instead of using only the AWS Management Console.

### AWS Console vs AWS CLI

| AWS Console | AWS CLI |
|---|---|
| Graphical interface | Command-line interface |
| Uses buttons and menus | Uses terminal commands |
| Useful for visual exploration | Useful for automation |
| Repetitive operations may require manual work | Commands can be reused in scripts |

### Why DevOps Engineers Use AWS CLI

- Automate repetitive AWS operations.
- Retrieve information about AWS resources.
- Manage EC2 instances and S3 buckets.
- Interact with CloudWatch.
- Integrate AWS operations into scripts and automation workflows.

## 6. AWS CLI Installation and Configuration

### Step 1: Install AWS CLI

AWS CLI version 2 can be installed using the official AWS installation instructions.

Reference: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html

Verify the installation:

```bash
aws --version
```

Example output:

```text
aws-cli/2.x.x Python/3.x Linux/...
```

### Step 2: Configure AWS CLI

Run:

```bash
aws configure
```

It asks for the following information:

```text
AWS Access Key ID:
AWS Secret Access Key:
Default region name:
Default output format:
```

Example:

```text
AWS Access Key ID: YOUR_ACCESS_KEY
AWS Secret Access Key: YOUR_SECRET_KEY
Default region name: ap-south-2
Default output format: json
```

### Configuration Details

| Field | Description |
|---|---|
| Access Key ID | Identifies the access key |
| Secret Access Key | Secret component of the credentials |
| Default Region | Default AWS Region for applicable commands |
| Output Format | Format in which command results are displayed |

**Security Best Practices:**

- Never share AWS access keys.
- Never upload credentials to GitHub.
- Never hardcode credentials in scripts.
- Never commit real credentials or `.env` files.
- Prefer temporary credentials through IAM Identity Center or approved role-based authentication for human access.

### Step 3: Verify AWS Identity

Run:

```bash
aws sts get-caller-identity
```

This command displays information about the AWS identity associated with the current credentials.

Successful authentication confirms that the CLI can identify the configured AWS identity.

However, authentication does not automatically grant permission to access every AWS service.

- Authentication: Who are you?
- Authorization: What are you allowed to do?

## 7. Important AWS CLI Commands

| Command | Purpose |
|---|---|
| `aws --version` | Check AWS CLI version |
| `aws configure` | Configure AWS CLI credentials and defaults |
| `aws sts get-caller-identity` | Check the current AWS identity |
| `aws ec2 describe-instances` | Retrieve EC2 instance information |
| `aws s3 ls` | List S3 buckets |
| `aws s3 ls s3://BUCKET_NAME/` | List objects in an S3 bucket |
| `aws cloudwatch list-metrics` | List available CloudWatch metrics |
| `aws help` | Display general AWS CLI help |

### Specifying a Region

```bash
aws ec2 describe-instances --region ap-south-2
```

The `--region` option specifies the AWS Region in which the command should operate.

## 8. AWS CLI Command Structure

Example:

```bash
aws ec2 describe-instances --region ap-south-2
```

Breakdown:

| Component | Meaning |
|---|---|
| `aws` | AWS CLI program |
| `ec2` | AWS service |
| `describe-instances` | Operation |
| `--region` | Command option |
| `ap-south-2` | AWS Hyderabad Region |

Another example:

```bash
aws s3 ls
```

- `aws` – AWS CLI program
- `s3` – S3 service
- `ls` – List operation

Understanding this structure makes it easier to learn commands for different AWS services.

## 9. Using AWS CLI with CloudWatch

AWS CLI can interact with CloudWatch APIs to retrieve metric information directly from the terminal.

### Example: Retrieve EC2 CPU Utilization

```bash
aws cloudwatch get-metric-statistics \
  --namespace AWS/EC2 \
  --metric-name CPUUtilization \
  --dimensions Name=InstanceId,Value=i-1234567890abcdef0 \
  --start-time 2026-12-05T09:00:00Z \
  --end-time 2026-12-05T10:00:00Z \
  --period 300 \
  --statistics Average \
  --region ap-south-2
```

Replace the example instance ID with the actual EC2 instance ID.

### Explanation of Parameters

| Parameter | Description |
|---|---|
| `--namespace AWS/EC2` | Specifies the EC2 metric namespace |
| `--metric-name CPUUtilization` | Specifies the CPU utilization metric |
| `--dimensions` | Identifies the EC2 instance |
| `--start-time` | Beginning of the requested time range |
| `--end-time` | End of the requested time range |
| `--period 300` | Aggregation period of 300 seconds (5 minutes) |
| `--statistics Average` | Retrieves average CPU utilization |
| `--region` | Specifies the AWS Region |

The command returns metric statistics for the requested time range.

**Important:** A query may return no datapoints if matching metric data is unavailable for the selected instance, Region, or time range.

### Key Relationship

- CloudWatch collects and stores monitoring information.
- AWS CLI allows engineers to interact with CloudWatch through terminal commands.
- Engineers can retrieve metrics without navigating through the AWS Console.

## 10. CloudWatch in a DevOps Environment

Consider an application running on an EC2 instance.

A typical monitoring workflow:

1. EC2 runs the application.
2. CloudWatch collects available performance metrics.
3. Application and system logs are sent to CloudWatch Logs.
4. CloudWatch Alarms monitor configured metric thresholds.
5. SNS notifications or other configured actions alert engineers.
6. DevOps engineers investigate and resolve the issue.

### Role of Each AWS Service

| Service / Feature | Responsibility |
|---|---|
| EC2 | Runs applications |
| CloudWatch Metrics | Monitors numerical performance measurements |
| CloudWatch Logs | Collects and stores log data |
| CloudWatch Alarms | Detects configured metric conditions |
| SNS | Sends notifications |
| AWS CLI | Interacts with AWS services through commands |

## 11. Common Misunderstandings

| Incorrect Understanding | Correct Understanding |
|---|---|
| CloudWatch only monitors EC2 | CloudWatch monitors many AWS services and applications |
| Metrics and logs are the same | Metrics are numerical measurements; logs are recorded events |
| An alarm automatically fixes a server | An alarm detects a condition and can trigger configured actions |
| AWS CLI automatically provides administrator access | Permissions depend on the configured AWS identity and its policies |
| Installing AWS CLI is enough to access AWS | Valid credentials and appropriate permissions are also required |
| Every EC2 metric is available automatically | Some operating system-level metrics require the CloudWatch Agent |

## 12. Cost and Security Considerations

- CloudWatch usage can incur charges depending on metrics, alarms, logs, ingestion, and storage.
- Configure log retention to avoid storing unnecessary logs indefinitely.
- Monitor AWS billing and usage.
- Protect AWS credentials and avoid exposing access keys.
- Follow IAM least-privilege principles.
- Use secure authentication methods and appropriate permissions.

## 13. Quick Revision

| Concept | Key Point |
|---|---|
| Amazon CloudWatch | AWS monitoring and observability service |
| Metrics | Numerical measurements collected over time |
| Logs | Records of application and system events |
| Log Group | Collection of related log streams |
| Log Stream | Sequence of log events |
| Alarm | Monitors metrics against configured conditions |
| OK | Alarm condition is not currently met |
| ALARM | Alarm condition has been met |
| INSUFFICIENT_DATA | Insufficient data to evaluate |
| AWS CLI | Command-line tool for interacting with AWS |
| `aws configure` | Configures AWS CLI credentials and defaults |
| `aws sts get-caller-identity` | Checks the current AWS identity |
| `aws ec2 describe-instances` | Retrieves EC2 instance information |
| `aws cloudwatch get-metric-statistics` | Retrieves CloudWatch metric statistics |

