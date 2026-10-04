---
title: S3 Bucket Enumeration
description: >-
  S3 bucket and object inspection with anonymous versus signed access, policy checks, prefixes, and error interpretation.
icon: right-left
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# S3 Bucket Enumeration

## S3 Bucket Enumeration — Cheat Sheet

{% hint style="info" %}
**What is S3 Bucket Enumeration?**

S3 enumeration examines bucket existence, region, object listings, and access configuration. Listing permission and object-read permission are separate; a denied listing does not establish whether known object keys are readable.
{% endhint %}

<details open>

<summary>Endpoint and Anonymous Checks</summary>

{% code title="Inspect an expected bucket endpoint" overflow="wrap" %}
```bash
curl --include 'https://example-lab-assets.s3.amazonaws.com/'
```
{% endcode %}

{% code title="Read response headers for a known object" overflow="wrap" %}
```bash
curl --head 'https://example-lab-assets.s3.amazonaws.com/public/marker.txt'
```
{% endcode %}

{% code title="Request an anonymous prefix listing" overflow="wrap" %}
```bash
aws s3api list-objects-v2 --bucket example-lab-assets --prefix public/ --max-items 10 --no-sign-request
```
{% endcode %}

{% code title="Inspect a known object anonymously" overflow="wrap" %}
```bash
aws s3api head-object --bucket example-lab-assets --key public/marker.txt --no-sign-request
```
{% endcode %}

Error behavior can depend on identity and permissions; keep the full request context.

{% code title="Interpret S3 errors by operation" overflow="wrap" %}
```text
AccessDenied: this operation is denied
NoSuchBucket: bucket name not found
NoSuchKey: requested key not found
PermanentRedirect: check the bucket region and endpoint
```
{% endcode %}

</details>

<details open>

<summary>Signed Inventory</summary>

{% code title="Check the active AWS identity" overflow="wrap" %}
```bash
aws sts get-caller-identity --profile review
```
{% endcode %}

{% code title="List buckets visible to that identity" overflow="wrap" %}
```bash
aws s3api list-buckets --profile review
```
{% endcode %}

{% code title="Inspect bucket region" overflow="wrap" %}
```bash
aws s3api get-bucket-location --bucket example-lab-assets --profile review
```
{% endcode %}

{% code title="List a bounded set of object metadata" overflow="wrap" %}
```bash
aws s3api list-objects-v2 --bucket example-lab-assets --max-items 10 --query 'Contents[].{Key:Key,Size:Size}' --profile review
```
{% endcode %}

{% code title="Inspect prefix structure" overflow="wrap" %}
```bash
aws s3api list-objects-v2 --bucket example-lab-assets --delimiter / --max-items 20 --profile review
```
{% endcode %}

</details>

<details open>

<summary>Configuration Review</summary>

{% code title="Inspect public access block settings" overflow="wrap" %}
```bash
aws s3api get-public-access-block --bucket example-lab-assets --profile review
```
{% endcode %}

{% code title="Inspect the bucket policy" overflow="wrap" %}
```bash
aws s3api get-bucket-policy --bucket example-lab-assets --profile review
```
{% endcode %}

{% code title="Inspect policy public status" overflow="wrap" %}
```bash
aws s3api get-bucket-policy-status --bucket example-lab-assets --profile review
```
{% endcode %}

{% code title="Inspect bucket ACL grants" overflow="wrap" %}
```bash
aws s3api get-bucket-acl --bucket example-lab-assets --profile review
```
{% endcode %}

Bucket owner enforced disables ACL-based access decisions.

{% code title="Inspect Object Ownership controls" overflow="wrap" %}
```bash
aws s3api get-bucket-ownership-controls --bucket example-lab-assets --profile review
```
{% endcode %}

</details>
