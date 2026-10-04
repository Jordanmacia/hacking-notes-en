---
title: Cloud Security
description: >-
  Cloud security principles for identity, network isolation, logging, and resource protection.
icon: cloud-arrow-up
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

# Cloud Security

## Cloud Security — Cheat Sheet

{% hint style="info" %}
**What is Cloud Security?**

Cloud security protects cloud identities, workloads, data, networks, and configuration from misuse or compromise.
{% endhint %}

Commands assume configured CLI identities. AWS examples without an explicit profile use the CLI's current configuration; select the same profile consistently. Replace uppercase identifiers with resource IDs from the current account, subscription or project; permission checks and resource discovery may have different scopes.

<details open>

<summary>Identity & Scope</summary>

{% code title="Resolve AWS principal using a named CLI profile" overflow="wrap" %}
```bash
aws sts get-caller-identity --profile audit --output json
```
{% endcode %}

{% code title="Inspect selected Azure account and tenant" overflow="wrap" %}
```bash
az account show --query '{subscription:id,tenant:tenantId,user:user.name}' -o json
```
{% endcode %}

{% code title="Show active Google Cloud identities" overflow="wrap" %}
```bash
gcloud auth list --filter=status:ACTIVE
```
{% endcode %}

{% code title="Read the current Google Cloud project setting" overflow="wrap" %}
```bash
gcloud config get-value project
```
{% endcode %}

</details>

<details open>

<summary>Permissions & Trust</summary>

{% code title="Inspect a specific AWS role trust document" overflow="wrap" %}
```bash
aws iam get-role --role-name AuditRole --query 'Role.AssumeRolePolicyDocument'
```
{% endcode %}

{% code title="Enumerate role grants for a specific Azure principal" overflow="wrap" %}
```bash
az role assignment list --assignee PRINCIPAL_ID --all -o table
```
{% endcode %}

{% code title="Retrieve project-level Google Cloud IAM bindings" overflow="wrap" %}
```bash
gcloud projects get-iam-policy PROJECT_ID --format=json
```
{% endcode %}

{% code title="Read AWS account password policy" overflow="wrap" %}
```bash
aws iam get-account-password-policy --profile audit
```
{% endcode %}

</details>

<details open>

<summary>Storage & Network Exposure</summary>

{% code title="Check AWS account-level S3 public access blocks" overflow="wrap" %}
```bash
aws s3control get-public-access-block --account-id ACCOUNT_ID
```
{% endcode %}

{% code title="Inspect ingress rules on an EC2 security group" overflow="wrap" %}
```bash
aws ec2 describe-security-groups --group-ids sg-0123456789abcdef0
```
{% endcode %}

{% code title="Review an Azure network security group" overflow="wrap" %}
```bash
az network nsg show -g RESOURCE_GROUP -n NSG_NAME -o json
```
{% endcode %}

{% code title="Inspect a Google Cloud bucket IAM policy" overflow="wrap" %}
```bash
gcloud storage buckets get-iam-policy gs://BUCKET_NAME
```
{% endcode %}

</details>

<details open>

<summary>Audit Visibility</summary>

{% code title="List AWS trail configurations including shadow trails" overflow="wrap" %}
```bash
aws cloudtrail describe-trails --include-shadow-trails
```
{% endcode %}

{% code title="Inspect Azure diagnostic settings on a resource" overflow="wrap" %}
```bash
az monitor diagnostic-settings list --resource RESOURCE_ID
```
{% endcode %}

{% code title="Query recent Google Cloud admin activity" overflow="wrap" %}
```bash
gcloud logging read 'logName:"cloudaudit.googleapis.com%2Factivity"' --project=PROJECT_ID --limit=20 --format=json
```
{% endcode %}

</details>
