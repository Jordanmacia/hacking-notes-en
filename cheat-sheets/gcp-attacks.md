---
title: GCP Attacks
description: >-
  Google Cloud attack paths through IAM, service accounts, metadata, and storage.
icon: ship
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

# GCP Attacks

## GCP Attacks — Cheat Sheet

{% hint style="info" %}
**What are GCP Attacks?**

Google Cloud attack paths often begin with a workload identity or service account and expand through IAM grants, impersonation and resource access. The effective permissions can come from a resource policy or from inherited project, folder and organization policies.
{% endhint %}

Replace uppercase identifiers with project, location and service-account values. Service-account impersonation requires the appropriate permission on the target account; metadata queries run from a Google Cloud workload.

<details open>

<summary>Project & Principal Discovery</summary>

{% code title="List visible project IDs and names" overflow="wrap" %}
```bash
gcloud projects list --format='table(projectId,name)'
```
{% endcode %}

{% code title="Inspect a project identity policy" overflow="wrap" %}
```bash
gcloud projects get-iam-policy PROJECT_ID --format=json
```
{% endcode %}

{% code title="List service accounts within a project" overflow="wrap" %}
```bash
gcloud iam service-accounts list --project=PROJECT_ID --format='table(email,displayName)'
```
{% endcode %}

</details>

<details open>

<summary>Service Account Trust & Keys</summary>

This resource-level policy does not include inherited project, folder or organization grants. Check those policies when determining effective impersonation access.

{% code title="Read direct service-account policy bindings" overflow="wrap" %}
```bash
gcloud iam service-accounts get-iam-policy SA_EMAIL --project=PROJECT_ID --format=json
```
{% endcode %}

{% code title="Enumerate user-managed key metadata" overflow="wrap" %}
```bash
gcloud iam service-accounts keys list --iam-account=SA_EMAIL --managed-by=user --project=PROJECT_ID
```
{% endcode %}

{% code title="Verify an impersonation path with a short-lived token" overflow="wrap" %}
```bash
gcloud auth print-access-token --impersonate-service-account=SA_EMAIL
```
{% endcode %}

{% code title="Check the identity available through VM metadata" overflow="wrap" %}
```bash
curl --noproxy '*' -sS -H 'Metadata-Flavor: Google' 'http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/email'
```
{% endcode %}

</details>

<details open>

<summary>Compute & Storage Exposure</summary>

{% code title="Inspect VM service accounts and network placement" overflow="wrap" %}
```bash
gcloud compute instances list --project=PROJECT_ID --format=json
```
{% endcode %}

{% code title="List firewall rules with source ranges and targets" overflow="wrap" %}
```bash
gcloud compute firewall-rules list --project=PROJECT_ID --format=json
```
{% endcode %}

{% code title="Read a bucket access policy" overflow="wrap" %}
```bash
gcloud storage buckets get-iam-policy gs://BUCKET_NAME
```
{% endcode %}

{% code title="List object names without downloading files" overflow="wrap" %}
```bash
gcloud storage ls gs://BUCKET_NAME/
```
{% endcode %}

</details>

<details open>

<summary>Workload Configuration</summary>

{% code title="Inspect a Cloud Run service and execution identity" overflow="wrap" %}
```bash
gcloud run services describe SERVICE_NAME --region=REGION --project=PROJECT_ID --format=yaml
```
{% endcode %}

{% code title="List secret identifiers without secret payloads" overflow="wrap" %}
```bash
gcloud secrets list --project=PROJECT_ID --format='table(name,createTime)'
```
{% endcode %}

{% code title="Inspect a Google Kubernetes Engine cluster" overflow="wrap" %}
```bash
gcloud container clusters describe CLUSTER_NAME --location=LOCATION --project=PROJECT_ID --format=yaml
```
{% endcode %}

</details>
