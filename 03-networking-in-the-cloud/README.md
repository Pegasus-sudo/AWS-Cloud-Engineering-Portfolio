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
| Internet Gateway | Internet connectivity for the public subnet |
| NAT gateway | Outbound internet connectivity for private-subnet resources, where configured |
| Route tables | Direct traffic according to subnet routing requirements |
| Security groups | Control inbound and outbound traffic to the server tiers |

### Intended traffic flow

1. Internet-bound traffic for the public subnet follows the route to the Internet Gateway.
2. The web server resides in the public subnet and handles application-facing traffic.
3. The private subnet uses a NAT gateway route for outbound internet access, as shown in the route-table evidence.
4. The web server is intended to communicate with the database server over TCP port 3306.
5. Security group rules control which traffic is permitted between the tiers.

## Work completed

- Explored the components of an Amazon VPC.
- Worked with VPC and subnet IPv4 CIDR ranges.
- Configured subnet routing using route tables.
- Configured internet-bound routing through an Internet Gateway.
- Reviewed the web server security group inbound HTTP rule.
- Completed the DIY challenge to allow database traffic over TCP port 3306.

## Screenshot evidence

The six screenshots below are the selected evidence set for this project.

| Evidence | Screenshot |
|---|---|
| Assignment objectives | [01-assignment-overview.png](./screenshots/01-assignment-overview.png) |
| Final network architecture | [02-final-network-architecture.png](./screenshots/02-final-network-architecture.png) |
| Web server security group HTTP inbound rule | [03-web-server-security-group-http-rule.png](./screenshots/03-web-server-security-group-http-rule.png) |
| Web server subnet details | [04-web-server-subnet-details.png](./screenshots/04-web-server-subnet-details.png) |
| Route table with NAT gateway route | [05-route-table-nat-route.png](./screenshots/05-route-table-nat-route.png) |
| Public route table with Internet Gateway route | [06-public-route-table-internet-gateway-route.png](./screenshots/06-public-route-table-internet-gateway-route.png) |

The security group screenshot shows inbound HTTP traffic on TCP port 80 with source `0.0.0.0/0` (Anywhere-IPv4). This is broad public access and should be treated as an exercise configuration, not a universal production recommendation.

## Security considerations and verification notes

- Separating web and database tiers into public and private subnets is a foundational network segmentation pattern.
- The shown HTTP rule permits traffic from any IPv4 address. In production, restrict inbound access where the application architecture allows.
- The private-subnet route shown in the evidence uses a NAT gateway for outbound routing; a NAT gateway does not provide unsolicited inbound internet access to private instances.
- Database access should be scoped to the web-server tier rather than exposed broadly to the internet.
- Route-table associations and routes should be checked to ensure internet access is limited to the intended subnet.

The TCP 3306 DIY challenge completion is learner-confirmed. The newly uploaded security group screenshot shows the web server's HTTP rule, not the database security group's TCP 3306 source rule. Therefore, the exact database security group source rule remains not independently verified by the current screenshot set.

## Key concepts practiced

Amazon VPC · IPv4 CIDR addressing · Public and private subnets · Internet Gateway · NAT gateway · Route tables · Security groups · Network segmentation · Database connectivity

## Scope and transparency

This project represents a guided AWS Cloud Quest learning exercise. It demonstrates familiarity with the listed AWS networking concepts and the completion of the assignment's DIY challenge; it is not presented as a production deployment or professional work experience.
