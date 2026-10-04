---
title: CI/CD Security
description: >-
  CI/CD security concerns in pipelines, build agents, artifacts, and deployment secrets.
icon: triangle-exclamation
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

# CI/CD Security

## CI/CD Security — Cheat Sheet

{% hint style="info" %}
**What is CI/CD Security?**

CI/CD security concerns the code and identities that build, test and deploy applications. Untrusted inputs, privileged workflow triggers, shared runners and artifact consumers can cross trust boundaries and expose deployment permissions.
{% endhint %}

These searches flag workflow locations for review. A trigger, action or expression is not vulnerable by itself: trace who controls its input, which code is checked out and what permissions the job receives.

<details open>

<summary>Workflow Trust Boundaries</summary>

{% code title="Locate privileged workflow triggers" overflow="wrap" %}
```bash
rg -n 'pull_request_target|workflow_run' .github/workflows
```
{% endcode %}

{% code title="Find untrusted event expressions requiring review" overflow="wrap" %}
```bash
rg -n 'github\.event\.(pull_request|issue|comment|head_commit)' .github/workflows
```
{% endcode %}

{% code title="Locate checkout operations and branch overrides" overflow="wrap" %}
```bash
rg -n 'actions/checkout|ref:|persist-credentials:' .github/workflows
```
{% endcode %}

{% code title="Inspect third-party action references for immutable pinning" overflow="wrap" %}
```bash
rg -n 'uses:' .github/workflows
```
{% endcode %}

</details>

<details open>

<summary>Execution & Permissions</summary>

{% code title="Inspect token permission declarations" overflow="wrap" %}
```bash
rg -n 'permissions:|write-all|id-token:' .github/workflows
```
{% endcode %}

{% code title="Locate persistent self-hosted runners" overflow="wrap" %}
```bash
rg -n 'runs-on:|self-hosted' .github/workflows
```
{% endcode %}

{% code title="Find artifact and cache trust paths" overflow="wrap" %}
```bash
rg -n 'download-artifact|upload-artifact|actions/cache' .github/workflows
```
{% endcode %}

</details>

<details open>

<summary>GitHub Repository Review</summary>

{% code title="List workflow definitions" overflow="wrap" %}
```bash
gh workflow list --repo OWNER/REPO
```
{% endcode %}

{% code title="Inspect recent execution events" overflow="wrap" %}
```bash
gh run list --repo OWNER/REPO --limit 20 --json databaseId,event,headBranch,conclusion
```
{% endcode %}

{% code title="Inspect default workflow token permissions" overflow="wrap" %}
```bash
gh api repos/OWNER/REPO/actions/permissions/workflow
```
{% endcode %}

{% code title="List secret identifiers without values" overflow="wrap" %}
```bash
gh secret list --repo OWNER/REPO
```
{% endcode %}

</details>
