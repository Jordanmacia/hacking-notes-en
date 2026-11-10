---
title: "Cloud Security Cheat Sheet: Permissions and Privilege Escalation"
description: >-
  Cloud assessment commands for AWS credentials, permissions, privilege escalation and lateral movement, with Azure and GCP enumeration workflows.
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

<summary>AWS Credential Enumeration</summary>

{% code title="Who am I? — shows account ID, user/role ARN" overflow="wrap" %}
```bash
aws sts get-caller-identity
```
{% endcode %}

{% code title="List policies attached to a user" overflow="wrap" %}
```bash
aws iam list-attached-user-policies --user-name <user>
```
{% endcode %}

{% code title="List groups the user belongs to" overflow="wrap" %}
```bash
aws iam list-groups-for-user --user-name <user>
```
{% endcode %}

{% code title="Enumerate all IAM permissions by brute-forcing API calls" overflow="wrap" %}
```bash
python3 enumerate-iam.py --access-key AKIA... --secret-key ...
```
{% endcode %}

{% code title="AWS exploitation framework — automated privilege escalation and enumeration" overflow="wrap" %}
```text
pacu
```
{% endcode %}

</details>

<details open>

<summary>AWS Privilege Escalation</summary>

{% code title="iam:CreatePolicyVersion — create new policy version with AdministratorAccess" overflow="wrap" %}
```bash
aws iam create-policy-version --policy-arn <arn> --policy-document file://admin.json --set-as-default
```
{% endcode %}

{% code title="iam:PassRole + ec2:RunInstances — create EC2 with admin role attached" overflow="wrap" %}
```bash
aws ec2 run-instances --iam-instance-profile Name=AdminRole --image-id ami-xxx --instance-type t2.micro
```
{% endcode %}

{% code title="iam:PassRole + lambda:CreateFunction + lambda:InvokeFunction — Lambda privesc" overflow="wrap" %}
```bash
aws lambda create-function --function-name privesc --role arn:aws:iam::ACCT:role/AdminRole ...
```
{% endcode %}

{% code title="sts:AssumeRole — assume higher-privileged role" overflow="wrap" %}
```bash
aws sts assume-role --role-arn arn:aws:iam::ACCT:role/HighPrivRole --role-session-name pwn
```
{% endcode %}

{% code title="glue:CreateDevEndpoint — endpoint receives credentials of passed role" overflow="wrap" %}
```bash
aws glue create-dev-endpoint --endpoint-name pwn --role-arn arn:aws:iam::ACCT:role/AdminRole
```
{% endcode %}

</details>

<details open>

<summary>AWS Lateral Movement</summary>

{% code title="List all accessible S3 buckets" overflow="wrap" %}
```bash
aws s3 ls
```
{% endcode %}

{% code title="Download entire bucket contents" overflow="wrap" %}
```bash
aws s3 cp s3://bucket/ . --recursive
```
{% endcode %}

{% code title="List all EC2 instances with IPs and tags" overflow="wrap" %}
```bash
aws ec2 describe-instances --query 'Reservations[].Instances[].[InstanceId,PublicIpAddress,Tags]'
```
{% endcode %}

{% code title="List all secrets in Secrets Manager" overflow="wrap" %}
```bash
aws secretsmanager list-secrets
```
{% endcode %}

{% code title="Retrieve secret value — credentials, API keys, DB passwords" overflow="wrap" %}
```bash
aws secretsmanager get-secret-value --secret-id <name>
```
{% endcode %}

</details>

<details open>

<summary>GCP Enumeration</summary>

{% code title="List current authenticated identities" overflow="wrap" %}
```bash
gcloud auth list
```
{% endcode %}

{% code title="List all accessible GCP projects" overflow="wrap" %}
```bash
gcloud projects list
```
{% endcode %}

{% code title="List service accounts in current project" overflow="wrap" %}
```bash
gcloud iam service-accounts list
```
{% endcode %}

{% code title="List all VM instances across zones" overflow="wrap" %}
```bash
gcloud compute instances list
```
{% endcode %}

{% code title="List all accessible GCS buckets" overflow="wrap" %}
```bash
gcloud storage ls
```
{% endcode %}

</details>

<details open>

<summary>Azure Enumeration</summary>

{% code title="List accessible Azure subscriptions" overflow="wrap" %}
```bash
az account list
```
{% endcode %}

{% code title="List all virtual machines" overflow="wrap" %}
```bash
az vm list -o table
```
{% endcode %}

{% code title="List Key Vaults — may contain secrets, certificates, keys" overflow="wrap" %}
```bash
az keyvault list
```
{% endcode %}

{% code title="List all storage accounts" overflow="wrap" %}
```bash
az storage account list
```
{% endcode %}

{% code title="List all RBAC role assignments across subscription" overflow="wrap" %}
```bash
az role assignment list --all
```
{% endcode %}

</details>
