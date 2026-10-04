---
title: Cloud Attacks
description: >-
  Common cloud attack paths across identities, metadata services, storage, and permissions.
icon: cloud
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

# Cloud Attacks

## Cloud Attacks — Cheat Sheet

{% hint style="info" %}
**What are Cloud Attacks?**

Cloud attacks exploit the relationship between identities, workloads and service permissions. Metadata services can expose workload identity context, while overly broad access or weak role trust can enable movement into other resources.
{% endhint %}

Metadata probes run from the relevant cloud workload and may be blocked by network or metadata settings. Replace named resource placeholders with account-specific values; metadata reachability alone does not imply usable credentials.

<details open>

<summary>Workload Identity</summary>

{% code title="Identify caller and account context" overflow="wrap" %}
```bash
aws sts get-caller-identity --profile lab
```
{% endcode %}

{% code title="Inspect EC2 instance profile role attachments" overflow="wrap" %}
```bash
aws iam list-instance-profiles --profile lab
```
{% endcode %}

{% code title="Inspect an Azure VM managed identity" overflow="wrap" %}
```bash
az vm show -g LAB_GROUP -n LAB_VM --query identity
```
{% endcode %}

{% code title="Inspect Google Cloud VM identities and scopes" overflow="wrap" %}
```bash
gcloud compute instances describe LAB_VM --zone=ZONE --project=PROJECT_ID --format='json(serviceAccounts)'
```
{% endcode %}

</details>

<details open>

<summary>Metadata Boundaries</summary>

{% code title="Request a short-lived EC2 IMDSv2 metadata session token" overflow="wrap" %}
```bash
IMDS_TOKEN=$(curl --noproxy '*' -sS -X PUT -H 'X-aws-ec2-metadata-token-ttl-seconds: 60' http://169.254.169.254/latest/api/token)
```
{% endcode %}

{% code title="Query EC2 metadata with a previously saved IMDS token" overflow="wrap" %}
```bash
curl --noproxy '*' -sS -H "X-aws-ec2-metadata-token: $IMDS_TOKEN" http://169.254.169.254/latest/meta-data/
```
{% endcode %}

{% code title="Query a Google Cloud instance metadata key" overflow="wrap" %}
```bash
curl --noproxy '*' -sS -H 'Metadata-Flavor: Google' http://metadata.google.internal/computeMetadata/v1/instance/id
```
{% endcode %}

{% code title="Query Azure compute metadata with its required header" overflow="wrap" %}
```bash
curl --noproxy '*' -sS -H 'Metadata: true' 'http://169.254.169.254/metadata/instance/compute?api-version=2021-02-01'
```
{% endcode %}

</details>

<details open>

<summary>Trust & Access Paths</summary>

{% code title="Read the trust document for a candidate AWS role" overflow="wrap" %}
```bash
aws iam get-role --role-name LAB_ROLE --query Role.AssumeRolePolicyDocument
```
{% endcode %}

Successful role assumption depends on caller permissions, role trust and applicable explicit denies.

{% code title="Test an AWS role assumption path" overflow="wrap" %}
```bash
aws sts assume-role --role-arn arn:aws:iam::123456789012:role/LAB_ROLE --role-session-name review
```
{% endcode %}

{% code title="Inspect bucket policy principals and conditions" overflow="wrap" %}
```bash
aws s3api get-bucket-policy --bucket lab-example-bucket
```
{% endcode %}

{% code title="Inspect project bindings for broad service-account grants" overflow="wrap" %}
```bash
gcloud projects get-iam-policy PROJECT_ID --format=json
```
{% endcode %}

</details>
