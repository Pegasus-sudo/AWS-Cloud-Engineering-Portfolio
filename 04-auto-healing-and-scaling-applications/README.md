# Auto-Healing and Scaling Applications

## Overview

This AWS Cloud Quest assignment explores how an EC2 Auto Scaling group can manage application capacity using a reusable launch template, a custom Amazon Machine Image (AMI), target-tracking scaling, and scheduled actions.

The exercise used a game-server workload. The captured evidence shows a source EC2 instance, a custom AMI, a launch template, an Auto Scaling group, a CPU-based target-tracking policy, running instances, and a daily scheduled scale-down configuration.

> **Completion note:** The AWS Cloud Quest assignment, including its DIY scheduled-scaling task, is completed and documented. This is a guided learning exercise, not a production deployment. The retained screenshots document the configurations and states captured during the exercise; they are not a production reliability test.

## Objectives

- Create an EC2 Auto Scaling group.
- Assign EC2 instances to the group.
- Configure scaling based on CPU utilization.
- Configure a scheduled action intended to reduce capacity to zero every day at 01:00 AM.

## Architecture and components

1. **EC2 source instance:** A running instance named `Game Server` was used as the starting point for the server image.
2. **Custom AMI:** An image named `GameServer` was created and appeared in the account's AMI list.
3. **Launch template:** `GameServerTemplate` was created using the custom AMI. The template review showed a `t3.micro` instance type, a 20 GiB EBS volume, and the `WebServerSecurityGroup` security group.
4. **Auto Scaling group:** The group `RegularCustomerGameServer` was created using the launch template. The console initially showed the group updating capacity.
5. **Target tracking:** An enabled target-tracking policy named `Target Tracking Policy` used average CPU utilization with a target value of 70 and a 300-second instance warm-up.
6. **CloudWatch monitoring:** The captured high-CPU alarm used a threshold of CPUUtilization greater than 70 for 3 datapoints within 3 minutes. Its displayed state was OK at capture time.
7. **Scheduled action:** The DIY configuration screen shows a daily action at 01:00 UTC with desired capacity 0, minimum 1, and maximum 1.

## Implementation evidence

| Step | Evidence | What it demonstrates |
|---|---|---|
| 1 | [EC2 source instance](./screenshots/01-ec2-source-instance-running.png) | The original Game Server EC2 instance was running and passed its 3/3 status checks. |
| 2 | [Game server application](./screenshots/02-game-server-application-validation.png) | The game-server landing page was reachable through the instance's public IPv4 address over HTTP. |
| 3 | [Custom AMI](./screenshots/03-custom-game-server-ami-created.png) | The `GameServer` AMI appeared in the AMI list. |
| 4 | [Launch template](./screenshots/04-game-server-launch-template-created.png) | The `GameServerTemplate` launch template was created. |
| 5 | [Auto Scaling group](./screenshots/05-auto-scaling-group-capacity.png) | The `RegularCustomerGameServer` group was present and the console showed capacity being updated. |
| 6 | [Target-tracking policy](./screenshots/06-target-tracking-policy-enabled.png) | The target-tracking policy was successfully created and enabled at a 70% average CPU target. |
| 7 | [Running instances](./screenshots/07-auto-scaled-instances-running.png) | Three EC2 instances were visible as running, each with 3/3 status checks passed. |
| 8 | [CloudWatch CPU alarm](./screenshots/08-cloudwatch-high-cpu-alarm.png) | The high-CPU alarm condition and its OK state were visible. |
| 9 | [Scheduled scale-down configuration](./screenshots/09-daily-scale-down-configuration.png) | The scheduled action form showed a daily 01:00 UTC recurrence and desired capacity of 0. |

## Important scheduled-scaling correction

The completed DIY task documents a daily scheduled scale-down configuration with these values:

- Recurrence: every day
- Cron expression: `0 1 * * *`
- Time zone: `Etc/UTC`
- Desired capacity: `0`
- Minimum capacity: `1`
- Maximum capacity: `1`

These are the values shown in the retained configuration evidence and are documented as part of the completed Cloud Quest exercise. The minimum and maximum values are recorded as configured in the lab; the screenshots do not independently demonstrate the Auto Scaling group reaching zero running instances after the scheduled action. Also note that 01:00 is shown in UTC, not Pakistan Standard Time.

## What was demonstrated vs. what remains unverified

### Completed and documented in this Cloud Quest exercise

- A source EC2 instance was running with successful status checks.
- A custom game-server AMI was created.
- A launch template was created using the custom AMI.
- An Auto Scaling group was created and shown updating capacity.
- A 70% average CPU target-tracking policy was created and enabled, with a 300-second warm-up.
- Three EC2 instances were visible in the running state with 3/3 status checks passed.
- A CloudWatch high-CPU alarm was displayed in the OK state.
- The DIY daily scheduled scale-down task was completed and documented with desired capacity 0 at 01:00 UTC.

### Evidence limitations

- A controlled unhealthy-instance event followed by a successful Auto Scaling replacement is not captured.
- The screenshots do not show a CPU-load test crossing the threshold and triggering scale-out.
- The retained scheduled-action screenshot records the intended daily desired capacity of 0, but does not show a post-execution zero-instance state.

## Security and operational considerations

- The application was accessed over plain HTTP using a public IP address. This is suitable only as a temporary lab validation method; production applications should use TLS and a controlled ingress design.
- Restrict security-group ingress to the required source ranges and ports. Avoid exposing administrative access broadly.
- Keep launch-template AMI and instance settings versioned and review changes before rolling them out.
- Use Auto Scaling health checks and CloudWatch alarms deliberately; distinguish instance health replacement from metric-based capacity scaling.
- Scheduled actions use an explicit time zone. Confirm the intended business time zone before relying on a schedule.
- Review minimum, maximum, and desired capacity together when adapting scheduled scaling configurations. The values shown here are retained as part of the completed learning exercise.

## Key takeaways

This exercise connected the EC2 image and launch-template workflow with Auto Scaling group management, CloudWatch target tracking, and scheduled capacity changes. It also provided practice documenting scheduled capacity settings and distinguishing configured values from outcomes that require separate runtime verification.

## Environment

- AWS Region shown in the console: US East (N. Virginia)
- Instance type shown in the launch-template workflow: `t3.micro`
- Storage shown in the launch-template summary: 20 GiB EBS
- Application validation: HTTP through a public IPv4 address

