# Day 32 – AWS S3: Buckets, Permissions & Versioning

**Date:** 03 December 2026 

**Github Upload Date:** 09 December 2026 

**Topic:** Amazon S3, Bucket Management, Access Control, Versioning

---

## 1. Quick Revision

| Concept | Remember |
|---|---|
| S3 | AWS object storage service |
| Bucket | Container for storing objects |
| Object | Actual stored data |
| Object Key | Unique name/path of an object |
| IAM Policy | Permissions attached to an identity |
| Bucket Policy | Permissions attached to a bucket |
| Block Public Access | Prevents accidental public exposure |
| Versioning | Maintains multiple versions of objects |
| Delete Marker | Marks a versioned object as deleted |
| Storage Class | Determines storage characteristics and pricing |

**Important permissions:**

- `s3:ListBucket` → List objects in a bucket.
- `s3:GetObject` → Read/download objects.
- `s3:PutObject` → Upload objects.
- `s3:DeleteObject` → Delete objects.

**Important ARN distinction:**

```text
arn:aws:s3:::my-devops-bucket
```
Identifies the bucket.

```text
arn:aws:s3:::my-devops-bucket/*
```
Identifies objects inside the bucket.

**Golden rule:** Explicit Deny overrides Allow.

---

## 2. What is Amazon S3?

**S3 (Simple Storage Service)** is an AWS object storage service used to store and retrieve data.

### Common use cases

- Store images, videos, PDFs and documents.
- Store application files and static website assets.
- Keep database backups.
- Store server logs.
- Store data for analytics.

**Key point:** S3 is object storage, not a traditional file system.

## 3. S3 Buckets

A **bucket** is a container used to store objects in Amazon S3.

Example:

```text
Bucket: devops-practice-storage

Objects:
├── server.log
├── screenshot.png
├── backup.zip
└── reports/
    └── system-report.txt
```

### Important concepts

| Concept | Description |
|---|---|
| Bucket | Container for objects |
| Object | Actual data/file stored in S3 |
| Object Key | Unique name/path identifying an object |
| Region | AWS Region where the bucket is created |
| Metadata | Information about an object, such as size and content type |
| Version ID | Identifier for a particular object version |

**Important points:**

- Bucket names must be globally unique across AWS general-purpose buckets.
- Every bucket is created in a specific AWS Region.
- S3 uses object keys rather than traditional directory structures.
- Folder-like paths are created using prefixes.

Example object key:

```text
reports/system-report.txt
```

Here, `reports/` is a prefix, not necessarily a real directory.

## 4. S3 Objects

An object consists of:

1. **Key:** Object name or identifier.
2. **Data:** Actual file contents.
3. **Metadata:** Information about the object.
4. **Version ID:** Identifies an object version when versioning is enabled.

Example:

```text
Bucket: my-devops-bucket
Object Key: reports/system-report.txt
Object Data: CPU usage is 45%
```

## 5. S3 Permissions and Access Control

S3 permissions determine who can access buckets and objects and what actions they can perform.

### A. IAM Policies

IAM policies are attached to IAM identities such as users, groups and roles.

They define permissions such as:

- List objects.
- Download objects.
- Upload objects.
- Delete objects.

Example: S3 read-only policy for one bucket.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "s3:ListBucket",
      "Resource": "arn:aws:s3:::my-devops-bucket"
    },
    {
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::my-devops-bucket/*"
    }
  ]
}
```

### Important S3 permissions

| Permission | Purpose |
|---|---|
| `s3:ListBucket` | List objects in a bucket |
| `s3:GetObject` | Read/download an object |
| `s3:PutObject` | Upload an object |
| `s3:DeleteObject` | Delete an object |

### B. Bucket Policies

A bucket policy is a resource-based policy attached directly to an S3 bucket.

It controls which principals can access the bucket and which actions they can perform.

| IAM Policy | Bucket Policy |
|---|---|
| Attached to an identity | Attached to a bucket |
| Defines what an identity can do | Defines access to bucket resources |

Both IAM policies and bucket policies can influence the final access decision.

### C. Block Public Access

S3 provides Block Public Access settings to prevent accidental public exposure.

For normal private storage:

- Keep Block Public Access enabled.
- Avoid public bucket policies.
- Do not make buckets public just to test uploads.

### D. AWS Permission Evaluation

Remember these rules:

1. An applicable Allow grants permission.
2. If no applicable Allow exists, access is denied by default (implicit deny).
3. An applicable explicit Deny overrides an Allow.

**Key point:** Explicit Deny always overrides Allow.

## 6. S3 Versioning

Versioning allows S3 to preserve multiple versions of the same object.

Example:

First upload:

```text
config.txt

Environment = Development
```

Second upload with the same object key:

```text
config.txt

Environment = Production
```

### Without Versioning

The new upload replaces the current object content.

### With Versioning

S3 retains the previous version and creates a new version.

| Action | Result |
|---|---|
| First upload | Version 1 created |
| Upload same key again | Version 2 created |
| Delete object | Delete marker added |
| Restore older version | Previous content can be recovered |

### Delete Marker

When versioning is enabled, deleting an object normally creates a delete marker instead of immediately removing all previous versions.

Older versions remain available until explicitly deleted.

### Versioning states

- **Never enabled:** Object version history is not maintained.
- **Enabled:** New object versions are preserved.
- **Suspended:** New uploads no longer receive normal new version IDs, but previously stored versions remain.

Versioning can be suspended after being enabled, but it cannot be returned to the never-enabled state.

### Benefits of Versioning

- Recover accidentally overwritten files.
- Recover from ordinary accidental deletions.
- Maintain object history.
- Improve protection against user mistakes.

**Important:** Versioning is not a complete backup strategy. Previous versions consume storage and may incur charges.

## 7. S3 Storage Classes

Storage classes help optimize storage costs based on access patterns.

| Storage Class | Typical Use |
|---|---|
| S3 Standard | Frequently accessed data |
| S3 Intelligent-Tiering | Data with changing or uncertain access patterns |
| S3 Standard-IA | Infrequently accessed data |
| S3 Glacier Instant Retrieval | Archived data requiring fast retrieval |
| S3 Glacier Flexible Retrieval | Archived data where retrieval can take longer |
| S3 Glacier Deep Archive | Long-term archival |

**Remember:** Cheaper archival storage can involve retrieval charges and delays.

---

## 8. Practical: Create an S3 Bucket

### Step 1: Open S3

1. Sign in to AWS Management Console.
2. Search for S3.
3. Open Amazon S3.
4. Click **Create bucket**.

### Step 2: Configure the bucket

| Setting | Value |
|---|---|
| Bucket Type | General purpose |
| Bucket Name | Globally unique name |
| Region | Selected AWS Region |
| Object Ownership | ACLs disabled |
| Block Public Access | Keep enabled |
| Bucket Versioning | Enable |
| Encryption | Keep default server-side encryption |

Example bucket name:

```text
devops-practice-storage-2026-12345
```

### Step 3: Create the bucket

Click **Create bucket**.

The bucket should now appear in the S3 bucket list.

## 9. Upload a File to S3

Create a sample file on Linux:

```bash
echo "Learning AWS S3 - Day 32" > s3-practice.txt
```

Verify:

```bash
cat s3-practice.txt
```

Upload through AWS Console:

1. Open the bucket.
2. Click **Upload**.
3. Select **Add files**.
4. Choose `s3-practice.txt`.
5. Click **Upload**.

The file should appear under the bucket's Objects tab.

## 10. Test Object Access

### Test 1: Private Access

1. Open the uploaded object.
2. Copy its object URL.
3. Open the URL in an incognito browser without AWS authentication.

Expected result:

```text
AccessDenied
```

This is expected because the bucket is private.

### Test 2: Authenticated Access

Open the object through the AWS Console using an authorized AWS identity.

Download the object.

It should work if the identity has the required permissions.

| Situation | Expected Result |
|---|---|
| Authorized identity downloads object | Allowed |
| Anonymous user opens private object URL | Access Denied |
| Identity lacks `s3:GetObject` | Access Denied |

**Remember:** Private does not mean inaccessible. It means access is restricted to authorized principals.

## 11. Test S3 Versioning

Initially, the file contains:

```text
Learning AWS S3 - Day 32
```

Change the file:

```bash
echo "Updated S3 content - Version 2" > s3-practice.txt
```

Upload the same filename again to the same bucket.

Then:

1. Open the bucket.
2. Select **Show versions** in the Objects view.
3. Check the uploaded object.
4. Verify that two versions exist.

This confirms that versioning preserves previous object versions.

---

## 12. AWS CLI Commands for S3

### Configure AWS CLI

```bash
aws configure
```

Use secure credentials. Never commit access keys to GitHub or hardcode them in scripts.

### List buckets

```bash
aws s3 ls
```

### Create a bucket

```bash
aws s3 mb s3://YOUR-UNIQUE-BUCKET-NAME --region ap-south-1
```

### Enable versioning

```bash
aws s3api put-bucket-versioning \
  --bucket YOUR-UNIQUE-BUCKET-NAME \
  --versioning-configuration Status=Enabled
```

### Upload a file

```bash
aws s3 cp s3-practice.txt s3://YOUR-UNIQUE-BUCKET-NAME/
```

### List objects

```bash
aws s3 ls s3://YOUR-UNIQUE-BUCKET-NAME/
```

### Download a file

```bash
aws s3 cp s3://YOUR-UNIQUE-BUCKET-NAME/s3-practice.txt downloaded.txt
```

### Check versioning status

```bash
aws s3api get-bucket-versioning \
  --bucket YOUR-UNIQUE-BUCKET-NAME
```

Expected output:

```json
{
    "Status": "Enabled"
}
```

### List object versions

```bash
aws s3api list-object-versions \
  --bucket YOUR-UNIQUE-BUCKET-NAME
```

---

## 13. Common Mistakes

| Mistake | Result |
|---|---|
| Bucket name already exists | Bucket creation fails |
| Missing `s3:ListBucket` | Cannot list objects |
| Missing `s3:GetObject` | Cannot download objects |
| Incorrect bucket/object ARN | Access denied |
| Public access blocked | Anonymous public access is denied |
| Versioning disabled | Previous versions are not retained as version history |
| Deleting a versioned object | Normally creates a delete marker |

## 14. Security, Cost and Cleanup

- S3 storage and requests can incur charges.
- Keep practice buckets private.
- Never upload passwords, API keys or private keys.
- Keep Block Public Access enabled.
- Do not expose AWS access keys.
- Check AWS billing after completing the exercise.
- Delete unnecessary objects and all versions when finished.
- A versioned bucket must have its object versions and delete markers removed before the bucket can be deleted.
- Suspending versioning does not delete existing versions.

---

## 15. Quick Revision: Important Points

1. S3 is object storage, not a traditional file system.
2. Bucket names must be globally unique.
3. `s3:ListBucket` applies to the bucket ARN.
4. `s3:GetObject` applies to object ARNs.
5. Explicit Deny overrides Allow.
6. Block Public Access should remain enabled for private practice buckets.
7. Versioning protects against accidental overwrites and ordinary deletions.
8. Deleting a versioned object normally creates a delete marker.
9. Suspending versioning does not remove existing versions.
10. Old object versions can incur storage charges.

## 16. Day 32 Learning Outcomes

After completing this lesson, I should be able to:

- Explain Amazon S3 and its use cases.
- Understand buckets, objects and object keys.
- Explain IAM policies and bucket policies.
- Understand S3 permissions and Block Public Access.
- Explain object versioning and delete markers.
- Create an S3 bucket using AWS Console.
- Upload and download files.
- Test private object access.
- Verify object versions.
- Perform basic S3 operations using AWS CLI.

