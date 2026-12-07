# Day 30 – AWS IAM: Users, Groups, Roles & Policies

**Date:** 1 December 2026

**Github Upload Date:** 7 December 2026

**Goal:** Understand AWS IAM users, groups, roles, policies and the principle of least privilege. Learn to create an IAM user with limited permissions and protect AWS credentials.

## 1. What is IAM?

IAM stands for **Identity and Access Management**.

It is an AWS service used to manage identities and control access to AWS resources.

IAM answers two important questions:

- Authentication: Who are you?
- Authorization: What are you allowed to do?

Example:

A company has developers, testers and administrators. Each person requires different permissions to access AWS resources.

IAM allows administrators to control these permissions.

## 2. IAM Users

An IAM user represents an identity within an AWS account.

A user can represent a person or an application that requires an identity in AWS.

Example:

| IAM User | Responsibility |
|---|---|
| developer01 | Application development |
| tester01 | Testing |
| admin01 | Administration |

An IAM user can have:

- Console access using a password.
- Programmatic access using access keys, when required.
- Permissions through directly attached policies or group membership.

Important: Creating an IAM user does not automatically provide access to all AWS services.

## 3. IAM Groups

An IAM group is a collection of IAM users.

Instead of assigning identical permissions to multiple users individually, administrators can attach policies to a group.

Example:

1. Create a group called `Developers`.
2. Add developer users to the group.
3. Attach an appropriate development policy.
4. Group members receive the permissions granted through the group.

Benefits:

- Easier permission management.
- Reduces repeated configuration.
- Simplifies onboarding and offboarding.
- Provides consistent permissions to team members.

Remember: IAM groups contain users, not other groups or roles.

## 4. IAM Roles

An IAM Role is an identity with a set of permissions that can be assumed by a trusted entity.

When an entity assumes a role, AWS provides temporary security credentials.

Common use cases:

- EC2 instances accessing S3.
- AWS services accessing other AWS services.
- Cross-account access.
- Providing temporary permissions to users or applications.

### Example: EC2 accessing S3

Suppose an application running on an EC2 instance needs to read files from an S3 bucket.

Recommended approach:

1. Create an IAM role.
2. Attach a policy allowing access to the required S3 bucket.
3. Configure the EC2 instance to use the role through an instance profile.
4. AWS provides temporary credentials to the instance.
5. The application uses those credentials to access S3.

This avoids storing permanent AWS access keys inside application code.

### Two Important Role Policies

| Policy | Purpose |
|---|---|
| Trust Policy | Defines who or what can assume the role |
| Permissions Policy | Defines what actions the role can perform |

Example:

- Trust policy: Allows the EC2 service to assume the role.
- Permissions policy: Allows reading objects from a specific S3 bucket.

Remember: A role needs an appropriate trust relationship and permissions to be used successfully.

## 5. IAM Policies

An IAM policy is a JSON document that defines which AWS actions are allowed or denied on specific resources.

### Basic IAM Policy Structure

Example: Allow reading objects from an S3 bucket.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:ListBucket",
        "s3:GetObject"
      ],
      "Resource": [
        "arn:aws:s3:::my-learning-bucket",
        "arn:aws:s3:::my-learning-bucket/*"
      ]
    }
  ]
}
```

### Important Policy Elements

| Element | Meaning |
|---|---|
| Version | Policy language version |
| Statement | Contains permission rules |
| Effect | Allow or Deny |
| Action | AWS operations covered by the policy |
| Resource | AWS resources covered by the policy |

Explanation:

- `s3:ListBucket` allows listing bucket contents.
- `s3:GetObject` allows reading objects.
- The policy does not allow uploading or deleting objects.

The bucket name is an example and should be replaced with the actual bucket name.

### Types of IAM Policies

| Policy Type | Description |
|---|---|
| AWS Managed Policy | Created and maintained by AWS |
| Customer Managed Policy | Created and maintained by the customer |
| Inline Policy | Directly embedded in an IAM identity |

Customer managed policies are useful for reusable custom permissions.

## 6. Principle of Least Privilege

Least privilege means giving a user, application or role only the permissions required to perform its job.

Example:

A developer needs to read files from S3.

Correct approach:
- Give read-only access to the required S3 bucket.

Incorrect approach:
- Give full AdministratorAccess.

Benefits:

- Reduces accidental changes and deletions.
- Limits damage if credentials are compromised.
- Protects sensitive resources.
- Makes security easier to manage and audit.

Remember: Never provide unnecessary administrative permissions.

## 7. How IAM Permissions Work Together

AWS evaluates applicable policies to decide whether an action is allowed.

### Example

Suppose:

- IAM User: `developer01`
- IAM Group: `Developers`
- Group Policy: Allows reading S3 objects.
- User Policy: Allows viewing EC2 instances.

Result:

| Action | Result | Reason |
|---|---|---|
| Read S3 objects | Allowed | Group policy allows it |
| View EC2 instances | Allowed | User policy allows it |
| Delete S3 objects | Denied | No applicable Allow |
| Delete EC2 instances | Denied | No applicable Allow |

### Important IAM Permission Rules

**Rule 1: Explicit Allow**

An applicable Allow policy can grant permission to perform an action.

**Rule 2: Implicit Deny**

If no applicable policy allows an action, access is denied by default.

**Rule 3: Explicit Deny**

An explicit Deny overrides an Allow.

Example:

- Group policy allows reading S3.
- User policy explicitly denies reading S3.
- Final result: Access Denied.

**Rule 4: Additional Restrictions**

Other AWS policies and controls can further restrict access.

Examples:

- Permission boundaries.
- Service Control Policies (SCPs).
- Resource-based policies.
- Session policies.

Important: An Allow in one policy does not guarantee access if another applicable restriction blocks the action.

## 8. AWS Access Keys

Access keys are credentials used by applications and tools to make programmatic requests to AWS.

An access key contains two components:

| Component | Purpose |
|---|---|
| Access Key ID | Identifies the access key |
| Secret Access Key | Secret value used for authentication |

Common use cases:

- AWS CLI.
- Python applications using Boto3.
- Terraform.
- Deployment scripts.
- Automation tools.

### Security Practices

DO:

- Store credentials securely.
- Prefer temporary credentials and IAM roles.
- Grant only the required permissions.
- Rotate or deactivate long-term keys when necessary.

DON'T:

- Never share access keys.
- Never upload credentials to GitHub.
- Never hardcode keys in Python scripts.
- Never commit `.env` files containing secrets.
- Never expose credentials in public forums or chat messages.

### What if an Access Key Is Exposed?

1. Deactivate the exposed key immediately.
2. Investigate whether it was used.
3. Delete the compromised key.
4. Review AWS account activity and billing.
5. Create replacement credentials only if still necessary.

Important: Deleting an exposed key does not undo actions already performed using it.

## 9. Practical: Create an IAM User with Limited Permissions

Goal: Create an IAM user that can read objects from a specific S3 bucket without uploading or deleting files.

### Step 1: Open IAM

1. Sign in to the AWS Management Console.
2. Search for IAM.
3. Open IAM.
4. Select Users.
5. Choose Create user.

### Step 2: Create an IAM User

Example username:

`day30-limited-user`

Configure the required access according to the exercise.

### Step 3: Create a Custom Policy

1. Open IAM → Policies.
2. Choose Create policy.
3. Select the JSON editor.
4. Add a policy allowing `s3:ListBucket` and `s3:GetObject`.
5. Replace the example bucket name.
6. Name the policy `S3ReadOnlySpecificBucket`.
7. Create the policy.

### Step 4: Attach the Policy

1. Open IAM → Users.
2. Select `day30-limited-user`.
3. Open Permissions.
4. Choose Add permissions.
5. Select Attach policies directly.
6. Find and attach `S3ReadOnlySpecificBucket`.

### Step 5: Enable MFA

1. Open the IAM user.
2. Select Security credentials.
3. Find the MFA section.
4. Choose Assign MFA device.
5. Register an authenticator app or supported security key.
6. Complete verification.

### Step 6: Test Permissions

| Action | Expected Result |
|---|---|
| List specified S3 bucket | Allowed |
| Read an S3 object | Allowed |
| Upload an object | Denied |
| Delete an object | Denied |
| Access another bucket | Not allowed by this policy |

For this exercise, a dedicated IAM user is used to understand permissions. For regular human access, AWS generally recommends federation or IAM Identity Center with temporary credentials where appropriate.

## 10. Important Concepts Summary

| Concept | Meaning |
|---|---|
| IAM | Identity and Access Management |
| User | Identity within an AWS account |
| Group | Collection of IAM users |
| Role | Identity assumed by a trusted entity |
| Trust Policy | Defines who can assume a role |
| Permissions Policy | Defines what actions are allowed or denied |
| IAM Policy | JSON document defining permissions |
| Allow | Grants specified permissions |
| Explicit Deny | Overrides an Allow |
| Implicit Deny | Access denied when no applicable Allow exists |
| Least Privilege | Grant only necessary permissions |
| Access Key ID | Identifies a programmatic access key |
| Secret Access Key | Secret authentication credential |
| Temporary Credentials | Short-lived AWS credentials |

## 11. Key Learnings

- IAM manages identities and permissions in AWS.
- IAM users represent identities within an AWS account.
- IAM groups simplify permission management for multiple users.
- IAM roles provide temporary credentials when assumed.
- Trust policies define who can assume a role.
- Permissions policies define what a role can do.
- IAM policies use JSON to define Allow and Deny permissions.
- Explicit Deny overrides Allow.
- Without an applicable Allow, access is denied by default.
- Least privilege reduces security risks.
- EC2 applications should use IAM roles instead of hardcoded access keys.
- AWS credentials must never be shared or uploaded to GitHub.
- IAM is essential for securing AWS infrastructure and DevOps automation.
