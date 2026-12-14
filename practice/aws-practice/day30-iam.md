# Day 30 — IAM Users, Policies, and Access Keys

**Scheduled date:** 1 December 2026
**Catch-up date:** 14 December 2026
**Status:** Partial — IAM user/policy and read access tested; write-denial enforcement unresolved.

## Objective

Create an IAM user, attach a least-privilege policy, configure a CLI profile, and test allowed and disallowed S3 actions.

## Practical work

A local IAM user named `devops-trainee` was created:

```bash
aws --profile floci --endpoint-url http://localhost:4566 iam create-user   --user-name devops-trainee
```

A managed policy named `S3ReadOnlyPractice` was created and attached to the user. The policy was updated to version `v2` with these permissions:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "s3:ListAllMyBuckets",
      "Resource": "*"
    },
    {
      "Effect": "Allow",
      "Action": "s3:ListBucket",
      "Resource": "arn:aws:s3:::varshini-devops-practice"
    },
    {
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::varshini-devops-practice/*"
    }
  ]
}
```

The policy version was created and made default:

```bash
aws --profile floci --endpoint-url http://localhost:4566 iam create-policy-version   --policy-arn arn:aws:iam::000000000000:policy/S3ReadOnlyPractice   --policy-document file://s3-read-policy.json   --set-as-default
```

The policy was attached to `devops-trainee`, and an access key was created for the simulated user. A local AWS CLI profile named `trainee` was configured. Credential values are intentionally not recorded here.

## Access tests

The `trainee` profile successfully:

- Listed the S3 bucket.
- Downloaded `s3-practice.txt`.

The following write test also succeeded unexpectedly:

```bash
aws --profile trainee --endpoint-url http://localhost:4566 s3 cp   ~/aws-local-practice/s3/iam-test.txt   s3://varshini-devops-practice/
```

This upload should have been denied by the intended read-only policy. Because it succeeded, the test did **not** prove that Floci enforced the intended restriction. Possible emulator behavior or policy-enforcement limitations need separate investigation.

## Important lesson

A policy document looking correct is not enough. Verify effective permissions with both positive and negative tests. Do not claim least-privilege enforcement until prohibited actions are actually denied.

## Cleanup

The simulated access key was deleted. `iam list-access-keys --user-name devops-trainee` returned an empty `AccessKeyMetadata` list.

The IAM user and managed policy were not documented as deleted; do not assume they were removed.
