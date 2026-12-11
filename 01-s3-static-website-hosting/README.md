# Amazon S3 Static Website Hosting

**Learning track:** AWS Skill Builder — Cloud Quest: Cloud Practitioner  
**Assignment:** Cloud Computing Essentials  
**AWS service:** Amazon Simple Storage Service (Amazon S3)  
**Region shown in evidence:** US East (N. Virginia) — `us-east-1`  
**Status:** Completed (learner-reported; evidence reviewed)

## Scenario

The assignment describes a city web portal and asks for improved website reliability by hosting its static website content in an Amazon S3 bucket.

## Objectives

- Enable static website hosting on an S3 bucket.
- Review the bucket policy used to allow website visitors to retrieve objects.
- Complete the DIY task by renaming `index.html` to `waves.html`.

## Implementation and evidence review

The screenshots show the following:

1. **Bucket created:** The S3 console lists a bucket named `website-bucket-ac2f0c10-f3e9` in `us-east-1`.
2. **Website assets uploaded:** The bucket's Objects view reports five objects and visibly lists `error.html`, `index.html`, `main.js`, and `styles.css`. The fifth object is below the visible portion of the screenshot.
3. **Public access configuration:** The Permissions view shows Block all public access set to **Off** for this bucket.
4. **Bucket policy:** The displayed policy grants `s3:GetObject` to principal `*` for objects under this bucket. This is a public-read policy, allowing anonymous visitors to retrieve website objects.
5. **Default encryption:** The bucket's default encryption is shown as server-side encryption with Amazon S3 managed keys (**SSE-S3**).
6. **Static website hosting:** The Properties view shows static website hosting enabled, with hosting type set to **Host a static website** and `index.html` entered as the index document.
7. **Website response:** The browser screenshot shows the hosted **Beach Wave Conditions** page loading through the S3 website endpoint.

The learner also reports completing the DIY rename from `index.html` to `waves.html`. The submitted object-list screenshot is not sufficient to independently verify the renamed object's final name, so that specific step is recorded as learner-reported rather than screenshot-verified.

## Architecture overview

City residents access the city web portal through the S3 static website endpoint. The website's static files are stored as S3 objects in the hosting bucket. The bucket policy controls whether visitors can retrieve those objects.

## Security considerations

- The evidence shows a public-read bucket policy (`Principal: "*"` with `s3:GetObject`) and Block Public Access disabled. This is consistent with the exercise's public static-website hosting approach, but it means the website objects are publicly retrievable.
- Do not store secrets, credentials, private files, or sensitive data in a publicly readable website bucket.
- The screenshot shows SSE-S3 default encryption for newly stored objects.
- The browser screenshot uses the S3 website endpoint over HTTP (the browser labels it **Not secure**). For a production website requiring HTTPS and stronger delivery controls, consider Amazon CloudFront in front of the S3 origin and an appropriate access-control design.

## Evidence

| Screenshot | What it demonstrates |
|---|---|
| [00 — Assignment overview](./screenshots/00-assignment-overview.png) | Cloud Quest scenario, objectives, and DIY task |
| [01 — S3 bucket inventory](./screenshots/01-s3-bucket-inventory.png) | S3 bucket list and bucket name |
| [02 — S3 bucket objects](./screenshots/02-s3-bucket-objects.png) | Website object inventory |
| [03 — Block Public Access settings](./screenshots/03-s3-block-public-access-settings.png) | Block all public access is Off |
| [04 — Bucket policy](./screenshots/04-s3-bucket-policy-public-read.png) | Public `s3:GetObject` policy |
| [05 — Default encryption](./screenshots/05-s3-default-encryption.png) | SSE-S3 default encryption |
| [06 — Static website hosting](./screenshots/06-s3-static-website-hosting-enabled.png) | Hosting enabled and `index.html` index document |
| [07 — Browser output](./screenshots/07-static-website-browser-output.png) | Hosted Beach Wave Conditions page |

## Key AWS concepts

- S3 buckets and objects
- Static website hosting and index documents
- Bucket policies and public object access
- S3 Block Public Access
- Server-side encryption with S3-managed keys (SSE-S3)
- Static website endpoints

## Scope and limitations

This is a guided AWS Skill Builder Cloud Quest exercise, not a production deployment or evidence of professional operational experience. Configuration and outcomes are described only to the extent supported by the submitted screenshots and the learner's completion report.
