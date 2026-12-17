# 03 — Networking in the Cloud: VPC Networking

## Overview

This AWS Cloud Quest assignment focused on configuring the networking components of a Virtual Private Cloud (VPC) to support controlled internet connectivity and communication between a web server and a database server.

The exercise covered VPC addressing, public and private subnets, internet gateway connectivity, route tables, and security group rules. The assignment also included a DIY challenge to allow database traffic over TCP port 3306; this challenge was completed.

> **Scope note:** This is a guided AWS Cloud Quest learning exercise. It documents the configuration objectives and learner-reported completion, not a production deployment. Screenshots will be added to the `screenshots/` directory and reviewed before the evidence-based details are finalized.

## Architecture

The assignment scenario uses a VPC with one public subnet hosting a web server and one private subnet hosting a database server.

| Component | Address / purpose |
|---|---|
| VPC | `10.10.0.0/16` |
| Public subnet | `10.10.0.0/24` — web server |
| Private subnet | `10.10.2.0/24` — database server |
| Internet Gateway | Provides the VPC's internet gateway attachment |
| Route table | Directs internet-bound traffic toward the Internet Gateway for the public subnet |
| Security groups | Control inbound traffic to the web and database servers |

### Intended traffic flow

1. Internet-bound traffic reaches the VPC through the Internet Gateway.
2. The public subnet hosts the web server and permits the application traffic required by the scenario (shown as port 80 in the assignment diagram).
3. The web server communicates with the database server in the private subnet over TCP port 3306.
4. Security group rules restrict which traffic is allowed to reach each server.

## Tasks covered

- Explored the components that make up an Amazon VPC.
- Configured a route table associated with a subnet.
- Configured a route for internet-bound traffic through an Internet Gateway.
- Configured inbound security group rules to control access.
- Completed the DIY challenge by changing security group rules to allow traffic over TCP port 3306 into the database server.

## Security considerations

- A public/private subnet separation helps keep the database tier off direct public-subnet placement.
- Security groups should permit only the required application traffic.
- Database access should be limited to the web-server tier rather than opened broadly to the internet. The exact source configuration will be confirmed against the uploaded screenshots.
- Route-table associations and routes should be reviewed to ensure only the intended subnet has the required internet path.

## Evidence

Screenshots are pending upload. Once added, this section will link to the evidence and distinguish visible configuration from any outcomes reported separately.

Expected evidence includes:
- VPC and subnet configuration
- Route table and Internet Gateway configuration
- Web-server security group rules
- Database security group rule for TCP 3306
- DIY challenge completion

## Key concepts practiced

Amazon VPC · IPv4 CIDR addressing · Public and private subnets · Internet Gateway · Route tables · Security groups · Tiered application networking · Database access control

## Learning context

Completed as part of the **Networking in the Cloud** quest in AWS Cloud Quest. This documentation is intended to explain the networking concepts and configuration work represented by the assignment. It should not be interpreted as evidence of a production environment.
