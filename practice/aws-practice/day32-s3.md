# Day 32 — S3 Bucket and Object Operations

**Scheduled date:** 3 December 2026
**Catch-up date:** 14 December 2026
**Status:** Core S3 operations tested locally.

## Objective

Create an S3 bucket, upload a local file, list objects, and download an object for verification.

## Local file and bucket

Local working directory:

```text
~/aws-local-practice/s3
```

Bucket:

```text
varshini-devops-practice
```

The original file `s3-practice.txt` contained:

```text
My first local S3 practice using Floci.
```

The bucket was created and the file uploaded:

```bash
aws --profile floci --endpoint-url http://localhost:4566 s3 mb   s3://varshini-devops-practice

aws --profile floci --endpoint-url http://localhost:4566 s3 cp   ~/aws-local-practice/s3/s3-practice.txt   s3://varshini-devops-practice/
```

The bucket state disappeared after a Floci restart during the practice, so the bucket was recreated and the file uploaded again.

## Read/download verification

The simulated `trainee` profile listed the bucket and downloaded the object:

```bash
aws --profile trainee --endpoint-url http://localhost:4566 s3 ls

aws --profile trainee --endpoint-url http://localhost:4566 s3 cp   s3://varshini-devops-practice/s3-practice.txt   /tmp/s3-download.txt
```

The downloaded content was verified:

```bash
cat /tmp/s3-download.txt
```

Output:

```text
My first local S3 practice using Floci.
```

A second local file, `iam-test.txt`, was used for the IAM write-permission test. Its upload using the intended read-only `trainee` profile unexpectedly succeeded; see [Day 30 — IAM](day30-iam.md).

## Notes and caveats

- The local directory and the S3 bucket are separate locations. Uploading copies a local file into the bucket.
- The endpoint was Floci (`localhost:4566`), not real AWS S3.
- Versioning and public-access-block configuration were not verified in this session.
- Do not assume emulator persistence across restarts; verify bucket/object state after restarting Floci.
