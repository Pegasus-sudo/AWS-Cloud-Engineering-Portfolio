# AWS Cloud Engineering Portfolio

A practical portfolio documenting AWS infrastructure configurations, cloud architecture concepts, service implementations, and security controls explored through AWS Skill Builder and hands-on learning exercises.

Each project includes technical context, implementation notes, architecture explanations, security considerations, and selected screenshot evidence. The focus is on demonstrating understanding of AWS services and their configurations—not simply listing course progress.

## Projects and labs

| # | Project | AWS services and concepts | Status |
|---|---|---|---|
| 01 | [Amazon S3 Static Website Hosting](./01-s3-static-website-hosting/) | Amazon S3, static website hosting, bucket policies, public access, SSE-S3 | Completed and documented |
| 02 | [AWS IAM Least-Privilege Access Control](./02-iam-least-privilege-access/) | IAM users and groups, managed policies, EC2 and RDS read-only access, authorization testing | Completed and documented |
| 03 | [Networking in the Cloud: VPC Networking](./03-networking-in-the-cloud/) | Amazon VPC, CIDR addressing, public and private subnets, Internet Gateway, route tables, security groups, TCP 3306 database access | Completed and documented |
| 04 | [Auto-Healing and Scaling Applications](./04-auto-healing-and-scaling-applications/) | EC2, custom AMI, launch templates, Auto Scaling groups, target tracking, CloudWatch alarms, scheduled scaling | Completed and documented |
| 05 | [File Systems in the Cloud: Amazon EFS](./05-shared-file-storage-amazon-efs/) | Amazon EFS, EC2, EFS mount targets, NFS, shared file access across instances | Implemented and documented |

## Featured technical work

### 01 — Amazon S3 Static Website Hosting

Configured an S3 bucket for static website hosting, reviewed public-access settings and the bucket policy, examined default SSE-S3 encryption, and validated the hosted website through its S3 website endpoint.

**Key areas:** S3 bucket and object management · Static website hosting · Bucket policies · Public access considerations · Server-side encryption

[View project documentation and evidence](./01-s3-static-website-hosting/)

### 02 — AWS IAM Least-Privilege Access Control

Created an IAM user group named `SupportEngineers`, added a support engineer user, and attached `AmazonEC2ReadOnlyAccess` and `AmazonRDSReadOnlyAccess`. Tested the access boundary by attempting an EC2 instance termination; AWS denied the action because no identity-based policy allowed `ec2:TerminateInstances`.

**Key areas:** IAM users and groups · AWS managed policies · Least-privilege access · EC2 and RDS permissions · Authorization-denial validation

[View project documentation and evidence](./02-iam-least-privilege-access/)

### 03 — Networking in the Cloud: VPC Networking

Completed an AWS Cloud Quest networking assignment using a VPC with separate public and private subnets. The exercise covered IPv4 CIDR addressing, route-table configuration, Internet Gateway routing, and security group rules for communication between a web server and a database server. The DIY challenge to allow database traffic over TCP port 3306 was completed.

**Key areas:** VPC design · IPv4 CIDR addressing · Public and private subnets · Internet Gateway · Route tables · Security groups · Database connectivity

[View Project 03 documentation and selected screenshots](./03-networking-in-the-cloud/)

### 04 — Auto-Healing and Scaling Applications

Created a custom game-server AMI and launch template, then used them to create an EC2 Auto Scaling group. Configured an enabled target-tracking policy using 70% average CPU utilization and a 300-second instance warm-up. The retained console evidence shows three running EC2 instances with successful status checks and a CloudWatch high-CPU alarm in the OK state.

The DIY scheduled-scaling task was completed and documented with a daily 01:00 UTC action and desired capacity of 0. The retained configuration evidence also records minimum and maximum capacity values of 1; the README distinguishes the completed lab configuration from a separately observed zero-instance runtime outcome.

**Key areas:** EC2 AMIs · Launch templates · Auto Scaling groups · Target tracking · CloudWatch alarms · Scheduled scaling · Capacity boundaries

[View Project 04 documentation and selected screenshots](./04-auto-healing-and-scaling-applications/)

### 05 — File Systems in the Cloud: Amazon EFS

Created an encrypted Amazon EFS file system in a VPC, configured mount targets in two Availability Zones, and prepared EC2 security-group access for NFS traffic on TCP port 2049. Installed the EFS mount utilities on Linux instances and used the EFS mount helper with TLS and IAM mount options. The DIY evidence shows a third EC2 instance mounting the shared file system and reading a log containing entries from another instance.

The captured file-system configuration shows General Purpose performance mode, Bursting throughput mode, encryption at rest enabled, and automatic backups disabled. The screenshots demonstrate two Availability Zones with available mount targets; they do not establish mount-target coverage in a third Availability Zone. The current screenshots have been visually reviewed, but masking is incomplete and some AWS resource, network, session, and host identifiers remain readable. Do not treat the images as safely redacted or publish them until fully flattened redacted copies have been checked.

**Key areas:** Amazon EFS · EFS mount targets · EC2 · NFS / TCP 2049 · Linux mount helper · TLS and IAM mount options · Shared file access

[View Project 05 documentation and selected screenshots](./05-shared-file-storage-amazon-efs/)

## Skills and services explored

- **Compute and scaling:** Amazon EC2, AMIs, launch templates, Auto Scaling groups, target-tracking policies, scheduled scaling
- **Storage:** Amazon S3, Amazon EFS, EBS concepts
- **Networking:** Amazon VPC, IPv4 CIDR addressing, public and private subnets, Internet Gateway, route tables, security groups
- **Databases:** Amazon RDS
- **Monitoring and operations:** Amazon CloudWatch alarms, capacity management, service configuration, access validation
- **Identity and security:** AWS IAM, IAM users and groups, managed policies, security groups, bucket policies, public-access controls

This list reflects the services and concepts represented in the projects documented so far. It is not an exhaustive list of AWS services or a claim of production experience.

## Repository structure

```text
.
├── 01-s3-static-website-hosting/
│   ├── README.md
│   └── screenshots/
├── 02-iam-least-privilege-access/
│   ├── README.md
│   └── screenshots/
├── 03-networking-in-the-cloud/
│   ├── README.md
│   └── screenshots/
├── 04-auto-healing-and-scaling-applications/
│   ├── README.md
│   └── screenshots/
├── 05-shared-file-storage-amazon-efs/\n│   ├── README.md\n│   └── screenshots/\n└── README.md
```

## Documentation approach

Projects are organized around:
- **Objective and scenario** — the problem the exercise addresses.
- **Architecture** — AWS components and traffic or access flows.
- **Implementation** — configurations and service interactions represented in the evidence.
- **Security considerations** — permissions, network exposure, and relevant safeguards.
- **Evidence** — screenshots captured during the exercise.
- **Key takeaways** — technical concepts and operational considerations.

## Scope and transparency

Projects in this repository include guided AWS Skill Builder / Cloud Quest exercises. They are documented as practical learning implementations, not production deployments or professional work experience. Claims about configurations and outcomes are limited to available evidence and learner-confirmed completion details. Where an outcome has not yet been independently verified against a dedicated screenshot, that limitation is stated in the project documentation.

Additional projects will be added as more assignments are completed, reviewed, and documented.
