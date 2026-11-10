---
title: Cloud & DevOps
description: >-
  Cloud and DevOps security cheat sheets for AWS, Azure, GCP, Kubernetes, Docker
  containers, CI/CD pipelines, exposed secrets and software supply-chain
  testing.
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

# Cloud & DevOps

Explore cloud security and DevOps security cheat sheets for authorized penetration testing. Find practical commands, payloads, and workflows for AWS, Azure, Google Cloud, Kubernetes, Docker, CI/CD pipelines, secrets exposure, and software supply-chain security.

<table data-view="cards" data-full-width="true" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-bucket" style="color:cyan;">:bucket:</i></h3></td><td><h4>S3 Bucket Enumeration</h4></td><td>Amazon S3 enumeration commands for bucket discovery, object listings, anonymous access, ACLs, policies, writable storage and AWS identity checks.</td><td><a href="../s3-bucket-enumeration.md">s3-bucket-enumeration.md</a></td></tr><tr><td><h3><i class="fa-cloud" style="color:cyan;">:cloud:</i></h3></td><td><h4>Cloud Attacks</h4></td><td>Cloud attack examples for AWS, Azure and GCP metadata services, temporary credentials, S3 and IAM enumeration, and Kubernetes access paths.</td><td><a href="../cloud-attacks.md">cloud-attacks.md</a></td></tr><tr><td><h3><i class="fa-cloud-arrow-up" style="color:cyan;">:cloud-arrow-up:</i></h3></td><td><h4>Cloud Security</h4></td><td>Cloud assessment commands for AWS credentials, permissions, privilege escalation and lateral movement, with Azure and GCP enumeration workflows.</td><td><a href="../cloud-security.md">cloud-security.md</a></td></tr><tr><td><h3><i class="fa-cloud-sun" style="color:cyan;">:cloud-sun:</i></h3></td><td><h4>Azure Attacks</h4></td><td>Azure assessment commands for tenant discovery, access tokens, managed identities, RBAC, AzureHound collection, app consent and lateral movement.</td><td><a href="../azure-attacks.md">azure-attacks.md</a></td></tr><tr><td><h3><i class="fa-google" style="color:cyan;">:google:</i></h3></td><td><h4>GCP Attacks</h4></td><td>Google Cloud testing commands for metadata, service accounts, IAM, Cloud Storage, GKE, cloud functions and credential-based access paths.</td><td><a href="../gcp-attacks.md">gcp-attacks.md</a></td></tr><tr><td><h3><i class="fa-dharmachakra" style="color:cyan;">:dharmachakra:</i></h3></td><td><h4>Kubernetes</h4></td><td>Kubernetes security commands for pod discovery, service accounts, secrets, RBAC, privileged workloads, kubelet endpoints and etcd inspection.</td><td><a href="../kubernetes.md">kubernetes.md</a></td></tr><tr><td><h3><i class="fa-docker" style="color:cyan;">:docker:</i></h3></td><td><h4>Container Escape</h4></td><td>Container escape checks for privileged runtimes, Docker sockets, host mounts, cgroups, Linux capabilities and access to the underlying host.</td><td><a href="../docker-escape.md">docker-escape.md</a></td></tr><tr><td><h3><i class="fa-triangle-exclamation" style="color:cyan;">:triangle-exclamation:</i></h3></td><td><h4>CI/CD Security</h4></td><td>CI/CD security tests for pipeline injection, GitHub Actions, leaked secrets, self-hosted runners, OIDC trust and dependency supply-chain risks.</td><td><a href="../ci-cd-security.md">ci-cd-security.md</a></td></tr><tr><td><h3><i class="fa-link" style="color:cyan;">:link:</i></h3></td><td><h4>Dependency Confusion</h4></td><td>Dependency confusion testing references for package discovery, npm scopes, install scripts, ecosystem behavior, auditing and registry hardening.</td><td><a href="../dependency-confusion.md">dependency-confusion.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:cyan;">:key:</i></h3></td><td><h4>Secrets in Code</h4></td><td>Secret discovery patterns and commands for source files, configuration, Git history, cloud keys and entropy checks with gitleaks and TruffleHog.</td><td><a href="../secrets-in-code.md">secrets-in-code.md</a></td></tr></tbody></table>
