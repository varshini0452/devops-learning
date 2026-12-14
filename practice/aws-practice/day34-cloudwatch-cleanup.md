# Day 34 — CloudWatch Metrics, Alarm, and Cleanup

**Scheduled date:** 5 December 2026
**Catch-up date:** 14 December 2026
**Status:** Metric and alarm created; EC2 and exposed practice credentials/key pair cleaned up.

## Objective

Publish a test metric, create and inspect a CloudWatch alarm, terminate the simulated EC2 instance, and remove exposed practice credentials.

## Publish a custom metric

```bash
aws --profile floci --endpoint-url http://localhost:4566 cloudwatch put-metric-data   --namespace DevOpsPractice   --metric-name CPUUtilization   --value 45   --unit Percent
```

The metric was verified with:

```bash
aws --profile floci --endpoint-url http://localhost:4566 cloudwatch list-metrics   --namespace DevOpsPractice
```

The response listed namespace `DevOpsPractice` and metric name `CPUUtilization`.

The value `45` was manually published test data. It was not measured CPU usage from the simulated EC2 instance.

## Create and inspect an alarm

The following alarm was created:

```bash
aws --profile floci --endpoint-url http://localhost:4566 cloudwatch put-metric-alarm   --alarm-name DevOps-CPU-High   --namespace DevOpsPractice   --metric-name CPUUtilization   --statistic Average   --period 60   --threshold 80   --comparison-operator GreaterThanThreshold   --evaluation-periods 1
```

It was inspected with:

```bash
aws --profile floci --endpoint-url http://localhost:4566 cloudwatch describe-alarms   --alarm-names DevOps-CPU-High
```

Returned configuration included:

- Alarm name: `DevOps-CPU-High`
- Metric: `CPUUtilization`
- Namespace: `DevOpsPractice`
- Statistic: `Average`
- Period: `60` seconds
- Threshold: `80`
- Comparison: `GreaterThanThreshold`
- Evaluation periods: `1`
- State: `OK`
- Alarm actions: empty

The state was `OK` because the published sample value (45) was below the threshold (80). No SNS notification or other alarm action was configured. Notification delivery was not tested.

## Terminate the EC2 instance

```bash
aws --profile floci --endpoint-url http://localhost:4566 ec2 terminate-instances   --instance-ids i-acaebb7126635446b
```

The instance was subsequently verified as `terminated`:

```bash
aws --profile floci --endpoint-url http://localhost:4566 ec2 describe-instances   --instance-ids i-acaebb7126635446b   --query 'Reservations[].Instances[].[InstanceId,State.Name]'   --output table
```

## Credential and key-pair cleanup

The simulated IAM access key for `devops-trainee` was deleted. Verification:

```bash
aws --profile floci --endpoint-url http://localhost:4566 iam list-access-keys   --user-name devops-trainee
```

The response returned an empty `AccessKeyMetadata` list.

The simulated EC2 key pair `devops-practice-key` was deleted. Verification:

```bash
aws --profile floci --endpoint-url http://localhost:4566 ec2 delete-key-pair   --key-name devops-practice-key

aws --profile floci --endpoint-url http://localhost:4566 ec2 describe-key-pairs
```

The delete operation returned success, and the subsequent key-pair list was empty.

## Final cleanup status

- EC2 instance: confirmed `terminated`.
- Simulated IAM access key: deleted and verified absent.
- Simulated EC2 key pair: deleted and verified absent.
- S3 bucket and IAM user/policy were not documented as deleted.
- Floci/Docker environment was left in place; no destructive container/volume cleanup was performed.

## Caveats

This was a local emulator exercise. The alarm did not monitor real EC2 CPU, and no notification action was configured. Real AWS CloudWatch behavior and billing were not validated.
