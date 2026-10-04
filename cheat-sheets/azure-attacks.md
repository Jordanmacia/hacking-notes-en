---
title: Azure Attacks
description: >-
  Azure attack paths involving identities, roles, resources, and cloud services.
icon: cloud-sun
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

# Azure Attacks

## Azure Attacks — Cheat Sheet

{% hint style="info" %}
**What are Azure Attacks?**

Azure attack paths connect Entra identities, managed identities and resource permissions. A weak trust relationship or overly broad role can let one identity reach resources beyond its intended scope; directory privileges and Azure RBAC must be assessed separately.
{% endhint %}

Commands use the Azure CLI identity and its current subscription. Replace uppercase identifiers with your resource names. Entra directory permissions and Azure resource roles are separate.

<details open>

<summary>Tenant & Subscription Context</summary>

{% code title="List subscriptions available to the signed-in identity" overflow="wrap" %}
```bash
az account list --query '[].{name:name,id:id,tenant:tenantId}' -o table
```
{% endcode %}

{% code title="Inspect the active subscription" overflow="wrap" %}
```bash
az account show -o json
```
{% endcode %}

{% code title="List resource groups in the active subscription" overflow="wrap" %}
```bash
az group list --query '[].{name:name,location:location}' -o table
```
{% endcode %}

</details>

<details open>

<summary>Entra Identity & Role Paths</summary>

{% code title="Inspect a service principal and application linkage" overflow="wrap" %}
```bash
az ad sp show --id APPLICATION_ID -o json
```
{% endcode %}

{% code title="Inspect group membership for a user" overflow="wrap" %}
```bash
az ad user get-member-groups --id USER_OBJECT_ID -o json
```
{% endcode %}

{% code title="Read the grants assigned to an identity" overflow="wrap" %}
```bash
az role assignment list --assignee PRINCIPAL_ID --all -o json
```
{% endcode %}

{% code title="Examine a custom role definition" overflow="wrap" %}
```bash
az role definition list --name ROLE_NAME -o json
```
{% endcode %}

</details>

<details open>

<summary>Managed Identity & Resource Configuration</summary>

{% code title="Inspect the identity attached to a virtual machine" overflow="wrap" %}
```bash
az vm show -g RESOURCE_GROUP -n VM_NAME --query identity -o json
```
{% endcode %}

{% code title="Read instance metadata from inside an Azure VM" overflow="wrap" %}
```bash
curl --noproxy '*' -sS -H 'Metadata: true' 'http://169.254.169.254/metadata/instance?api-version=2021-02-01'
```
{% endcode %}

{% code title="Inspect an App Service identity" overflow="wrap" %}
```bash
az webapp identity show -g RESOURCE_GROUP -n APP_NAME
```
{% endcode %}

{% code title="Review a storage account public-access setting" overflow="wrap" %}
```bash
az storage account show -g RESOURCE_GROUP -n ACCOUNT_NAME --query allowBlobPublicAccess
```
{% endcode %}

</details>

<details open>

<summary>Secret Access Boundaries</summary>

{% code title="Read Key Vault RBAC and network configuration" overflow="wrap" %}
```bash
az keyvault show -g RESOURCE_GROUP -n VAULT_NAME --query properties -o json
```
{% endcode %}

{% code title="List secret names and attributes without values" overflow="wrap" %}
```bash
az keyvault secret list --vault-name VAULT_NAME --query '[].{name:name,enabled:attributes.enabled}' -o table
```
{% endcode %}

{% code title="Inspect an individual secret version metadata" overflow="wrap" %}
```bash
az keyvault secret list-versions --vault-name VAULT_NAME --name SECRET_NAME -o table
```
{% endcode %}

</details>
