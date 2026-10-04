---
title: Kubernetes
description: >-
  Kubernetes security across clusters, workloads, RBAC, service accounts, and secrets.
icon: box-open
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

# Kubernetes

## Kubernetes — Cheat Sheet

{% hint style="info" %}
**What is Kubernetes?**

Kubernetes is a platform for deploying and managing containerized applications across clusters.
{% endhint %}

Replace `demo`, `app-pod` and other resource names with your workload. Kubernetes API permissions control the results; node-level access and `kubectl` access are separate.

<details open>

<summary>Context & Inventory</summary>

{% code title="Identify the selected cluster" overflow="wrap" %}
```bash
kubectl config current-context
```
{% endcode %}

{% code title="Inspect contexts without exposing credential material" overflow="wrap" %}
```bash
kubectl config get-contexts
```
{% endcode %}

{% code title="List workload placement and addresses" overflow="wrap" %}
```bash
kubectl get pods --all-namespaces -o wide
```
{% endcode %}

{% code title="Discover API resources available on this server" overflow="wrap" %}
```bash
kubectl api-resources
```
{% endcode %}

</details>

<details open>

<summary>RBAC & Service Accounts</summary>

{% code title="List actions allowed for the current namespace" overflow="wrap" %}
```bash
kubectl auth can-i --list -n demo
```
{% endcode %}

{% code title="Check whether secrets can be listed" overflow="wrap" %}
```bash
kubectl auth can-i list secrets -n demo
```
{% endcode %}

{% code title="Inspect role bindings for privilege relationships" overflow="wrap" %}
```bash
kubectl get rolebindings,clusterrolebindings --all-namespaces -o yaml
```
{% endcode %}

{% code title="Inspect a workload identity" overflow="wrap" %}
```bash
kubectl get serviceaccount workload-sa -n demo -o yaml
```
{% endcode %}

</details>

<details open>

<summary>Pod & Network Configuration</summary>

{% code title="Review security context, mounts and service account" overflow="wrap" %}
```bash
kubectl get pod app-pod -n demo -o yaml
```
{% endcode %}

{% code title="Check namespace Pod Security labels" overflow="wrap" %}
```bash
kubectl get namespace demo --show-labels
```
{% endcode %}

{% code title="Inspect traffic isolation rules" overflow="wrap" %}
```bash
kubectl get networkpolicy -n demo -o yaml
```
{% endcode %}

{% code title="Review the application service account token mount" overflow="wrap" %}
```bash
kubectl exec -n demo app-pod -- ls -l /var/run/secrets/kubernetes.io/serviceaccount
```
{% endcode %}

</details>

<details open>

<summary>Diagnostics & Exposure</summary>

{% code title="Inspect pod events and container errors" overflow="wrap" %}
```bash
kubectl describe pod app-pod -n demo
```
{% endcode %}

{% code title="Read recent application logs" overflow="wrap" %}
```bash
kubectl logs -n demo app-pod --tail=100
```
{% endcode %}

{% code title="Forward a local port to an application service" overflow="wrap" %}
```bash
kubectl port-forward -n demo service/app 8080:80
```
{% endcode %}

{% code title="List ingress hosts and backend routing" overflow="wrap" %}
```bash
kubectl get ingress --all-namespaces -o wide
```
{% endcode %}

</details>
