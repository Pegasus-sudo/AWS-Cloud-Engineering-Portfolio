# AWS IAM Least-Privilege Access Control

**Learning track:** AWS Skill Builder — Cloud Quest: Cloud Practitioner  
**Assignment:** Core Security Concepts  
**AWS service:** AWS Identity and Access Management (IAM)  
**Region shown in EC2 evidence:** US East (N. Virginia) — `us-east-1`  
**Status:** Completed (learner-reported; implementation evidence reviewed)

## Scenario

A stock exchange needs to ensure that its support engineers can inspect the AWS resources relevant to their roles without receiving unnecessary permissions to modify or delete those resources.

The exercise uses an IAM user group named `SupportEngineers` so that users in the group inherit a consistent set of permissions.

## Objectives

- Create an IAM group named `SupportEngineers`.
- Create the support engineer IAM user and add the user to the group.
- Grant read-only access to Amazon EC2.
- Complete the DIY objective by granting read-only access to Amazon RDS.
- Verify that the support engineer cannot terminate an EC2 instance.

## Architecture and access model

The group is the permission-management boundary. Its attached AWS managed policies are inherited by its member user.

```mermaid
flowchart TD
    A["IAM user: support-engineer-1"] --> B["IAM group: SupportEngineers"]
    B --> C["AmazonEC2ReadOnlyAccess"]
    B --> D["AmazonRDSReadOnlyAccess"]
    C --> E["EC2 resources: describe / view"]
    D --> F["Amazon RDS resources: read-only"]
    A -. "Attempt to terminate instance" .-> G["EC2 authorization"]
    G --> H["Denied: no policy allows ec2:TerminateInstances"]
```

## Implementation record

### 1. IAM group and user

The submitted screenshots document creation of the `SupportEngineers` group and the IAM user `support-engineer-1`, followed by adding the user to the group.

### 2. EC2 read-only permissions

The group was configured with the AWS-managed policy `AmazonEC2ReadOnlyAccess`. The evidence also shows the support engineer viewing the EC2 console and the WebServer instance.

### 3. Verify least privilege with a denied action

While signed in as `support-engineer-1`, an attempt was made to terminate the EC2 instance. AWS rejected the request with an authorization error stating that no identity-based policy allows the `ec2:TerminateInstances` action.

This is the key validation evidence: the user can inspect EC2 resources but is not authorized to perform the destructive termination operation.

### 4. RDS read-only permissions

The DIY objective was to grant the group read-only access to Amazon RDS. The screenshots show selection of the AWS-managed `AmazonRDSReadOnlyAccess` policy and the final group permissions page confirming that both managed policies are attached.

## Final group permissions

| AWS managed policy | Intended access |
|---|---|
| `AmazonEC2ReadOnlyAccess` | Read-only access to Amazon EC2 |
| `AmazonRDSReadOnlyAccess` | Read-only access to Amazon RDS |

The policies are attached to the group, so group members inherit these permissions.

## Evidence

| Screenshot | What it demonstrates |
|---|---|
| [00 — Assignment overview](./screenshots/00-assignment-overview.png) | Core Security Concepts scenario, goals, and RDS DIY objective |
| [01 — Create group and select EC2 read-only policy](./screenshots/01-create-support-engineers-group-ec2-readonly.png) | Group setup and EC2 read-only policy selection |
| [02 — Create support engineer user](./screenshots/02-create-support-engineer-iam-user.png) | IAM user creation |
| [03 — Add user to group](./screenshots/03-add-user-to-support-engineers-group.png) | Group membership configuration |
| [04 — Review user permissions](./screenshots/04-review-iam-user-permissions.png) | Permission review during setup |
| [05 — User created](./screenshots/05-iam-user-created-successfully.png) | Successful IAM user creation |
| [06 — View EC2 WebServer](./screenshots/06-ec2-webserver-visible-to-support-engineer.png) | EC2 resource visibility as the support engineer |
| [07 — EC2 termination confirmation](./screenshots/07-ec2-termination-confirmation.png) | Termination action initiated for permission testing |
| [08 — EC2 termination denied](./screenshots/08-ec2-termination-denied.png) | AWS denies `ec2:TerminateInstances` |
| [09 — Select RDS read-only policy](./screenshots/09-attach-rds-readonly-policy.png) | Selection of `AmazonRDSReadOnlyAccess` for the group |
| [10 — Final group policies](./screenshots/10-support-engineers-group-final-policies.png) | Both EC2 and RDS read-only managed policies attached |

## Security takeaways

- **Apply least privilege:** grant only the access required for a job function.
- **Use groups for consistent access management:** assign permissions to a role-oriented group instead of managing identical permissions independently for every user.
- **Separate observation from administration:** read-only access supports operational visibility without granting destructive actions.
- **Validate permissions:** an authorization-denial test provides practical evidence that a restricted action is not allowed.
- **Review managed policies:** AWS-managed policies are convenient, but their permission scope should be reviewed against organizational requirements.

## Scope and limitations

This is a guided AWS Skill Builder Cloud Quest exercise, not a production IAM design or evidence of professional operational experience. The screenshots substantiate group policy attachment, EC2 visibility, and denial of the EC2 termination action. They do not show a separate live test of an RDS read operation or an RDS write-denial attempt. No such test is claimed here.

For production environments, review the exact permissions granted by managed policies, prefer narrower customer-managed policies where appropriate, and regularly audit access.

## Skills and services

- AWS Identity and Access Management (IAM)
- IAM users and groups
- AWS managed policies
- Least-privilege access control
- Amazon EC2 permissions
- Amazon RDS permissions
- Authorization troubleshooting
