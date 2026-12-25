# File Systems in the Cloud: Shared Storage with Amazon EFS

## Overview

This project documents an AWS Skill Builder exercise that uses Amazon Elastic File System (Amazon EFS) to provide shared file storage for multiple Amazon EC2 instances.

The exercise creates an encrypted EFS file system in a VPC, configures mount targets in two Availability Zones, installs the EFS mount utilities on Linux instances, and verifies shared file access through a common log file.

> **Scope:** This is a guided learning exercise. The implementation and verification statements below are limited to the retained console and terminal evidence; this is not a production deployment.

## Assignment scenario

The AWS Solution Center request is to provide a managed file system that can be accessed by web servers across multiple locations. The assignment diagram depicts three web servers in separate Availability Zones, each connecting to the same EFS file system through a mount target. Each server writes its own entry to a shared `data/access.log` file.

The DIY goal is to connect a third EC2 instance to the same file system and verify that it can access files created by another instance.

![AWS Skill Builder assignment architecture](./screenshots/00-assignment-architecture.png)

## Objectives

- Create and configure an Amazon EFS file system.
- Configure mount targets for EC2 connectivity within the VPC.
- Allow NFS traffic from the intended EC2 security group.
- Install EFS mount utilities on Linux EC2 instances.
- Mount the same file system from multiple instances.
- Verify cross-instance file access, including the third-instance DIY task.

## Services and components

| Component | Service / feature | Role |
|---|---|---|
| Virtual network | Amazon VPC | Network boundary for EC2 instances and EFS mount targets |
| Compute | Amazon EC2 | Linux web-server instances accessing shared storage |
| Shared storage | Amazon EFS | Managed NFS file system shared across instances |
| Network endpoints | EFS mount targets | Provide connectivity to the file system from VPC subnets |
| Network control | EC2 security groups | Restrict NFS access to the required source |
| Client software | Amazon EFS mount helper / NFS utilities | Mount the EFS file system on Linux |

## Implementation

### 1. Review the EC2 environment and prepare network access

The EC2 inventory screenshot shows three web-server instances in the Running state. A dedicated security group was configured for EFS access. Its inbound rule uses NFS over TCP port 2049 and specifies the web-server security group as the source.

Evidence:
- [EC2 instances running](./screenshots/01-ec2-instances-running-redacted.png)
- [NFS security-group rule](./screenshots/02-efs-security-group-nfs-rule-redacted.png)

### 2. Create the EFS file system

The file system was created with the name `PetModels-EFS-1` in the `PetModels` VPC. The retained console evidence includes the successful creation notification and the file-system listing.

The review screen records these settings:

| Setting | Captured value |
|---|---|
| Performance mode | General Purpose |
| Throughput mode | Bursting |
| Encryption at rest | Enabled |
| Automatic backups | Disabled |
| Availability | Regional |

Evidence:
- [EFS file-system settings](./screenshots/04-efs-file-system-settings-redacted.png)
- [EFS file system created successfully](./screenshots/05-efs-file-system-created-redacted.png)

### 3. Configure mount targets

The EFS configuration and network screenshots show mount targets in two Availability Zones:

- `us-east-1a`
- `us-east-1b`

The console reports the mount-target changes as successfully submitted and both displayed mount targets as **Available**.

Evidence:
- [Mount-target configuration](./screenshots/03-efs-mount-target-configuration-redacted.png)
- [Available mount targets in two Availability Zones](./screenshots/07-efs-mount-targets-two-availability-zones-redacted.png)

### 4. Install EFS utilities and mount the file system

The terminal evidence shows the Amazon EFS client utilities being installed on an Amazon Linux EC2 instance. The later mount command uses the EFS mount helper with TLS and IAM mount options and mounts the file system at `/data`.

Evidence: [EFS mount utilities installation](./screenshots/06-install-efs-mount-utilities-redacted.png).

### 5. Verify shared file access from the third instance

The DIY verification screenshot shows the third web-server instance checking the EFS utilities, mounting the same EFS file system at `/data`, and reading the shared `efs-1-setup.log` file.

The displayed file contains entries identifying both **site B** and **site C**. The third instance appends its own site C entry and reads the shared file back. This supports the conclusion that the mounted file system exposes shared file content written from another instance.

Evidence: [Third-instance shared-file access](./screenshots/08-third-instance-shared-file-access-redacted.png).

## Validation summary

| Validation item | Evidence-based result |
|---|---|
| Three EC2 web-server instances provisioned | EC2 inventory shows three instances in Running state |
| EFS file system created | Console reports successful creation and shows the file system |
| Encryption at rest | Enabled in the file-system review screen |
| Performance and throughput modes | General Purpose and Bursting shown in review screen |
| NFS network rule | Security-group configuration shows NFS / TCP 2049 with a security-group source |
| Mount targets configured | Two Availability Zones are shown |
| Mount targets available | Console shows Available state for the displayed targets |
| EFS utilities installed | Terminal output shows `amazon-efs-utils` installation |
| Third-instance shared access | Shared log contains entries from site B and site C |

## Security and operational considerations

- **NFS access:** Restrict inbound TCP 2049 to the EC2 security group that requires EFS access. Avoid broad CIDR ranges or public exposure.
- **Encryption:** The captured file-system settings show encryption at rest enabled. The terminal mount command includes the `tls` option for encryption in transit.
- **IAM authorization:** The mount command includes the `iam` option. Ensure the instance role and EFS file-system policy grant only the required client permissions.
- **Backups:** Automatic backups are shown as disabled in the captured configuration. Enable and test an appropriate backup policy for workloads that require recovery.
- **Availability:** The evidence shows mount targets in two Availability Zones, not all three zones depicted in the assignment diagram. Do not claim three-AZ mount-target coverage from this evidence.
- **Screenshot sanitization:** Several files currently have a `-redacted` suffix, but visual inspection shows that masking is incomplete. Some AWS resource identifiers, network details, terminal session information, and host information remain readable. These images should **not be treated as safely redacted or shared publicly** until replaced with fully flattened copies and checked at full resolution. The suffix is only a filename; it does not establish that sensitive fields have been removed.
- **Cost management:** Remove temporary EC2 and EFS resources when the lab is complete if they are no longer required.

## Key concepts practiced

- Managed shared file storage with Amazon EFS
- EFS mount targets and Availability Zone placement
- EC2 security groups and NFS access on TCP 2049
- Linux EFS mount utilities and mount commands
- TLS and IAM mount options
- Cross-instance shared file access
- Evidence-based validation and security review

## Project status

**Implementation and third-instance shared-file verification documented.** The selected evidence set is organized in `screenshots/`, and the README links match the current filenames. The screenshots are not yet approved for public portfolio use because visual inspection identified remaining readable identifiers. Replace them with fully redacted, flattened copies before sharing the evidence publicly.
