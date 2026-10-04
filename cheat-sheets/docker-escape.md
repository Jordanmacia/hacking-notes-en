---
title: Container Escape
description: >-
  Container isolation weaknesses involving runtime sockets, host mounts, capabilities and kernel boundaries.
icon: gears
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

# Container Escape

{% hint style="info" %}
**What is Container Escape?**

A container escape crosses the isolation boundary between a workload and its host. Exposed runtime sockets, host mounts, excessive capabilities and kernel flaws can provide the missing access path. Commands inside a container and host-side Docker inspections require different access levels.
{% endhint %}

The first group runs inside a container; Docker inspection commands require daemon access on the host or through an exposed socket. An exposed socket may grant host-level control even when the container itself is restricted.

<details open>

<summary>Container Boundary</summary>

{% code title="Inspect effective identity and kernel" overflow="wrap" %}
```bash
id
uname -a
cat /proc/1/cgroup
```
{% endcode %}

{% code title="Inspect capabilities and process restrictions" overflow="wrap" %}
```bash
grep -E '^(Cap|Seccomp|NoNewPrivs)' /proc/self/status
```
{% endcode %}

{% code title="Locate runtime sockets and host mounts" overflow="wrap" %}
```bash
ls -l /var/run/docker.sock /run/containerd/containerd.sock 2>/dev/null
cat /proc/self/mountinfo
```
{% endcode %}

{% code title="Identify the cgroup filesystem version" overflow="wrap" %}
```bash
stat -fc %T /sys/fs/cgroup
```
{% endcode %}

</details>

<details open>

<summary>Host-Side Docker Review</summary>

{% code title="Inspect security flags and namespace sharing" overflow="wrap" %}
```bash
docker inspect demo --format '{{json .HostConfig}}'
```
{% endcode %}

{% code title="Inspect host paths mounted into a container" overflow="wrap" %}
```bash
docker inspect demo --format '{{json .Mounts}}'
```
{% endcode %}

{% code title="Inspect extra capabilities" overflow="wrap" %}
```bash
docker inspect demo --format '{{json .HostConfig.CapAdd}}'
```
{% endcode %}

{% code title="Inspect daemon security configuration" overflow="wrap" %}
```bash
docker info --format '{{json .SecurityOptions}}'
```
{% endcode %}

</details>

<details open>

<summary>Exposed Daemon</summary>

{% code title="Probe the Docker socket from the current environment" overflow="wrap" %}
```bash
curl --unix-socket /var/run/docker.sock http://localhost/_ping
```
{% endcode %}

{% code title="List containers reachable through daemon access" overflow="wrap" %}
```bash
curl --unix-socket /var/run/docker.sock http://localhost/containers/json
```
{% endcode %}

</details>
