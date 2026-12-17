# AWS Cloud Engineering Portfolio

A practical portfolio documenting AWS infrastructure implementations, cloud architecture concepts, service configurations, and security controls explored through AWS Skill Builder and hands-on labs.

Each entry includes technical context, implementation notes, architecture explanations, security considerations, and screenshot evidence. The goal is to demonstrate understanding of how AWS services are configured and how their controls behave—not simply record course progress.

## Projects and labs

| # | Project | AWS services and concepts | Status |
|---|---|---|---|
| 01 | [Amazon S3 Static Website Hosting](./01-s3-static-website-hosting/) | Amazon S3, static website hosting, bucket policies, public access, SSE-S3 | Completed and documented |
| 02 | [AWS IAM Least-Privilege Access Control](./02-iam-least-privilege-access/) | IAM users and groups, managed policies, EC2 read-only access, RDS read-only access, authorization testing | Completed and documented |
| 03 | [Networking in the Cloud: VPC Networking](./03-networking-in-the-cloud/) | Amazon VPC, CIDR addressing, public and private subnets, Internet Gateway, route tables, security groups, TCP 3306 database access | README added; screenshots pending |

## Featured technical work

### 01 — Amazon S3 Static Website Hosting

Configured an S3 bucket for static website hosting, reviewed public-access settings and the bucket policy, examined default SSE-S3 encryption, and validated the hosted website through its S3 website endpoint.

**Key areas:** S3 bucket and object management · Static website hosting · Bucket policies · Public access considerations · Server-side encryption

[View project documentation and evidence](./01-s3-static-website-hosting/)

### 02 — AWS IAM Least-Privilege Access Control

Created an IAM user group named `SupportEngineers`, added the support engineer user, and attached `AmazonEC2ReadOnlyAccess` and `AmazonRDSReadOnlyAccess`. Tested the access boundary by attempting an EC2 instance termination; AWS denied the action because no identity-based policy allowed `ec2:TerminateInstances`.

**Key areas:** IAM users and groups · AWS managed policies · Least-privilege access · EC2 and RDS permissions · Authorization-denial validation

[View project documentation and evidence](./02-iam-least-privilege-access/)

### 03 — Networking in the Cloud: VPC Networking

Worked through an AWS Cloud Quest networking assignment using a VPC with separate public and private subnets. The task covered route-table configuration, Internet Gateway routing, and security group rules for controlled connectivity between a web server and a database server. The DIY challenge to allow database traffic over TCP port 3306 was completed.

**Key areas:** VPC design · IPv4 CIDR addressing · Public and private subnets · Internet Gateway · Route tables · Security groups · Database connectivity

[View project documentation](./03-networking-in-the-cloud/)

## Skills and services explored

- **Compute and storage:** Amazon EC2, Amazon S3
- **Networking:** Amazon VPC, IPv4 CIDR addressing, public and private subnets, Internet Gateway, route tables
- **Databases:** Amazon RDS
- **Identity and security:** AWS IAM, IAM users and groups, managed policies, security groups, bucket policies, public-access controls
- **Cloud operations concepts:** service configuration, access validation, security review, and technical documentation

This list reflects the services and concepts represented in the projects documented so far; it is not an exhaustive list of AWS services or a claim of production experience.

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
│       └── README.md
└── README.md
```

## Documentation approach

Each project is organized around:
- **Objective and scenario** — the problem the exercise addresses.
- **Architecture** — AWS components and request or access flows.
- **Implementation** — configurations and service interactions shown in the evidence.
- **Security considerations** — permissions, exposure, and relevant safeguards.
- **Evidence** — screenshots captured during the exercise.
- **Key takeaways** — technical concepts and operational considerations.

## Scope and transparency

Some projects in this repository are guided AWS Skill Builder / Cloud Quest exercises. They are documented as practical learning implementations, not as production deployments or professional work experience. Claims about configuration and outcomes are limited to the screenshots and completion details available for each project. Where an outcome is learner-reported but not independently visible in the screenshots, the project documentation identifies that distinction.

More projects will be added as additional assignments are completed, reviewed, and documented.
