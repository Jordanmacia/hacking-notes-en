---
title: Dependency Confusion
description: >-
  Dependency confusion risks when package managers resolve public packages unexpectedly.
icon: link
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

# Dependency Confusion

## Dependency Confusion — Cheat Sheet

{% hint style="info" %}
**What is Dependency Confusion?**

Dependency confusion occurs when a resolver selects an unintended package from a public source instead of the expected internal package. Registry routing, namespace ownership, version precedence and lockfiles determine whether that substitution is possible.
{% endhint %}

Review package names and registry routing before resolving dependencies. A similarly named public package is a lead to investigate, not proof that the internal build will select it.

<details open>

<summary>Resolver Configuration</summary>

{% code title="Inspect default and scoped npm registries" overflow="wrap" %}
```bash
npm config get registry
npm config get @company:registry
```
{% endcode %}

{% code title="Inspect Python index settings and their source" overflow="wrap" %}
```bash
python -m pip config debug
```
{% endcode %}

{% code title="Locate private and public package resolution settings" overflow="wrap" %}
```bash
rg -n 'extra-index-url|index-url|registry|repositories' .npmrc pip.conf pyproject.toml pom.xml
```
{% endcode %}

</details>

<details open>

<summary>Package Identity</summary>

{% code title="Query public npm package provenance without installing it" overflow="wrap" %}
```bash
npm view @company/example name version dist.tarball repository --json --registry=https://registry.npmjs.org
```
{% endcode %}

{% code title="Inspect recorded npm download locations" overflow="wrap" %}
```bash
rg -n 'resolved|integrity' package-lock.json
```
{% endcode %}

Configured extra indexes can still influence this query. Use a clean pip configuration when attributing a result specifically to the public index.

{% code title="Check versions with a public Python primary index" overflow="wrap" %}
```bash
python -m pip index versions internal-example --index-url https://pypi.org/simple
```
{% endcode %}

{% code title="Inspect an installed Python package location" overflow="wrap" %}
```bash
python -m pip show internal-example
```
{% endcode %}

</details>

<details open>

<summary>Local Dependency Triage</summary>

{% code title="Inspect npm dependency graph" overflow="wrap" %}
```bash
npm ls --all
```
{% endcode %}

{% code title="Find lifecycle hook declarations" overflow="wrap" %}
```bash
rg -n 'preinstall|postinstall|prepare' -g 'package.json'
```
{% endcode %}

{% code title="Inspect installed Python versions" overflow="wrap" %}
```bash
python -m pip freeze
```
{% endcode %}

{% code title="Install locked dependencies while suppressing lifecycle hooks" overflow="wrap" %}
```bash
npm ci --ignore-scripts
```
{% endcode %}

</details>
