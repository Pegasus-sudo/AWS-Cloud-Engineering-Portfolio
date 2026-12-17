# 03 — Networking in the Cloud: VPC Networking

## Overview

This AWS Cloud Quest assignment focused on configuring a Virtual Private Cloud (VPC) to support controlled internet connectivity and communication between a web server and a database server.

The exercise covered VPC addressing, public and private subnets, Internet Gateway connectivity, route tables, and security group rules. The DIY challenge to allow database traffic over TCP port 3306 was also completed.

> **Learning context:** This is a guided AWS Cloud Quest exercise, documented as practical learning work rather than a production deployment.

## Architecture and addressing

The assignment scenario uses a VPC with a public subnet for the web server and a private subnet for the database server.

| Component | Address / purpose |
|---|---|
| VPC | `10.10.0.0/16` |
| Public subnet | `10.10.0.0/24` — web server |
| Private subnet | `10.10.2.0/24` — database server |
| Internet Gateway | Internet connectivity for the VPC |
| Route tables | Direct traffic according to subnet routing requirements |
| Security groups | Control inbound and outbound traffic to the server tiers |

### Intended traffic flow

1. Internet-bound traffic enters or leaves the public subnet through the Internet Gateway route.
2. The web server resides in the public subnet and handles the application-facing traffic.
3. The web server communicates with the database server in the private subnet over TCP port 3306.
4. Security group rules control which traffic is permitted between the tiers.

## Work completed

- Explored the components of an Amazon VPC.
- Worked with the VPC and subnet IPv4 CIDR ranges.
- Configured subnet routing using route tables.
- Configured internet-bound routing through an Internet Gateway.
- Configured inbound security group rules.
- Completed the DIY challenge to allow database traffic over TCP port 3306.

## Selected screenshot evidence

The following six screenshots are retained as the core evidence set. The filenames below are the current GitHub filenames; image redaction and consistent renaming will be handled separately.

| Evidence | Screenshot |
|---|---|
| Assignment objectives | [Assignment task.png](./screenshots/Assignment%20task.png) |
| Final network architecture | [Screenshot 2026-12-11 005937.png](./screenshots/Screenshot%202026-12-11%20005937.png) |
| VPC subnet configuration | [Screenshot 2026-12-10 214603.png](./screenshots/Screenshot%202026-12-10%20214603.png) |
| Route table configuration | [Screenshot 2026-12-10 214720.png](./screenshots/Screenshot%202026-12-10%20214720.png) |
| Internet Gateway route | [Screenshot 2026-12-10 215000.png](./screenshots/Screenshot%202026-12-10%20215000.png) |
| Web server security group | [Screenshot 2026-12-10 215419.png](./screenshots/Screenshot%202026-12-10%20215419.png) |

## Security considerations

- Separating the web and database tiers into public and private subnets is a foundational network segmentation pattern.
- Security groups should allow only the traffic required by the application.
- Database access should be scoped to the web-server tier rather than exposed broadly to the internet.
- Route-table associations and routes should be checked to ensure internet access is limited to the intended subnet.

The TCP 3306 DIY challenge completion is learner-confirmed. The exact database security group source rule should be treated as not independently verified until its dedicated screenshot is reviewed.

## Key concepts practiced

Amazon VPC · IPv4 CIDR addressing · Public and private subnets · Internet Gateway · Route tables · Security groups · Network segmentation · Database connectivity

## Scope and transparency

This project represents a guided AWS Cloud Quest learning exercise. It demonstrates familiarity with the listed AWS networking concepts and the completion of the assignment's DIY challenge; it is not presented as a production deployment or professional work experience.
