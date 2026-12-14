# Day 29 — AWS Account Security and Billing

**Scheduled date:** 30 November 2026
**Catch-up date:** 14 December 2026
**Status:** Partial — local identity/connectivity checked; real AWS account security and billing tasks not performed.

## Objective

Understand the foundational protections for an AWS account:

- Protect the root user.
- Enable multi-factor authentication (MFA).
- Avoid using root credentials for daily work.
- Set a budget and billing alert to detect unexpected costs.

## Practical work

Floci was running locally, and the AWS CLI was pointed at the local emulator.

```bash
aws --profile floci --endpoint-url http://localhost:4566 sts get-caller-identity
```

The returned identity was a local emulator root-like identity with account number `000000000000`. This confirmed CLI connectivity to Floci; it did **not** confirm access to a real AWS account.

## Concepts

- **Root user:** The original identity for a real AWS account. Protect it with MFA and avoid routine use.
- **MFA:** Adds a second authentication factor beyond a password.
- **Budget:** A cost threshold/forecast control used to monitor AWS spend.
- **Billing alert:** A notification configured to warn about spend or budget thresholds.

## Not performed

- No real AWS account was created.
- Root-user MFA was not configured.
- No real AWS Budget or billing alert was created.
- Floci's simulated account/budget behavior must not be treated as actual billing protection.

## Completion criteria for a real AWS environment

Only after deliberately choosing to use real AWS and understanding possible charges:

1. Secure the root user with MFA.
2. Create a separate administrative identity with least privilege.
3. Configure a small budget and notification recipients.
4. Verify the alert configuration in the real AWS billing console.

Do not create real cloud resources simply to make this local practice appear complete.
