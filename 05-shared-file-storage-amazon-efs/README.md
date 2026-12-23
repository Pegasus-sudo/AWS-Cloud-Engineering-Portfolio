# File Systems in the Cloud: Shared Storage with Amazon EFS

## Overview

This project documents an AWS Skill Builder assignment focused on implementing Amazon Elastic File System (Amazon EFS) as shared file storage for multiple Amazon EC2 instances.

The assignment scenario asks for a fully managed file system that can be accessed by web servers located in multiple Availability Zones. The intended outcome is for multiple EC2 instances to mount the same EFS file system and share files.

> **Project status:** Assignment brief received. Implementation and screenshot evidence have not yet been provided or verified. This README will be completed as the lab is performed.

## Assignment scenario

The AWS Solution Center request is to implement Amazon EFS so that a shared file system can be accessed across multiple branch locations.

The supplied assignment diagram shows three web-server instances in separate Availability Zones within a VPC. Each server connects to the same Amazon EFS file system through an EFS mount target. The diagram also illustrates each server writing a distinct entry to a shared `data/access.log` file.

## Practice lab goals

1. Launch and configure an Amazon EFS file system.
2. Mount the file system to an Amazon EC2 instance.
3. Connect a second EC2 instance to the same file system.
4. Share files between the two EC2 instances.

## DIY goals

1. Mount an EFS endpoint to a third EC2 instance.
2. Test that files are accessible from that EC2 instance.

## Architecture and services

| Component | AWS service / concept | Purpose |
|---|---|---|
| Virtual network | Amazon VPC | Network boundary for the EC2 instances and EFS mount targets |
| Compute | Amazon EC2 | Hosts the web-server instances that access shared storage |
| Shared file storage | Amazon EFS | Provides a common file system for multiple EC2 instances |
| Network access | EFS mount targets | Provide network endpoints for mounting EFS within Availability Zones |
| File access | NFS client / mount | Connects the Linux instances to the shared file system |

The assignment illustration depicts three Availability Zones (A, B, and C), each with a web server and an EFS mount target. Actual Availability Zone count, mount-target placement, security-group rules, and instance configuration will be documented from the completed lab evidence rather than assumed from the illustration.

## Planned implementation workflow

The following is the workflow implied by the assignment. Actual configuration values and command details will be added after the lab is completed.

### 1. Create and configure Amazon EFS

- Create an EFS file system.
- Review its network and mount-target configuration.
- Confirm the required connectivity between the EC2 instances and EFS.

### 2. Mount EFS on the first EC2 instance

- Prepare the EC2 instance for NFS-based mounting.
- Mount the EFS file system.
- Verify that the mounted file system is accessible.

### 3. Connect a second EC2 instance

- Configure the second EC2 instance to access the same EFS file system.
- Mount the shared file system.
- Create or access a test file to demonstrate shared storage.

### 4. Complete the DIY third-instance challenge

- Connect a third EC2 instance to the same EFS file system.
- Verify that the test data created from another instance is accessible.

## Evidence

Screenshots will be added to the [screenshots](./screenshots/) directory after the lab is performed and reviewed.

Planned evidence categories:
- Assignment overview and architecture.
- EFS file-system configuration and mount targets.
- EC2 instance configuration.
- EFS mount commands and successful mount output.
- Shared-file creation and cross-instance access.
- Third-instance DIY verification.

## Security and operational considerations

- Restrict EFS network access to the required NFS traffic (TCP 2049) from the intended EC2 security group.
- Avoid exposing NFS access broadly to the internet or unrelated network ranges.
- Use least-privilege security-group rules and review the VPC/subnet placement of mount targets.
- Do not commit AWS account IDs, lab identifiers, public IP addresses, credentials, or other sensitive values in screenshots.
- Consider encryption at rest and encryption in transit settings when documenting the actual file-system configuration.
- Remove temporary resources after the exercise if they are no longer needed, to avoid unnecessary charges.

## Key concepts

- Managed shared file storage with Amazon EFS.
- EC2 integration with NFS-based storage.
- EFS mount targets and Availability Zone placement.
- Shared file access across multiple compute instances.
- Network access control for file-system traffic.

## Project status

**Planned — assignment brief documented; lab implementation, verification, and screenshots are pending.**
