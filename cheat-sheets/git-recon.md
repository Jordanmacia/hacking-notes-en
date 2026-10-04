---
title: Git Recon
description: >-
  Git repository inspection for history, deleted files, configuration, secret-shaped changes, and exposed metadata.
icon: magnifying-glass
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

# Git Recon

## Git Recon — Cheat Sheet

{% hint style="info" %}
**What is Git Recon?**

Git reconnaissance examines repository files and history for information omitted from the current tree. Deleted or replaced content can remain in commits, tags, and objects; inspect an isolated repository copy when reviewing unfamiliar code.
{% endhint %}

<details open>

<summary>Repository Inventory</summary>

{% code title="Inspect the working tree without changing it" overflow="wrap" %}
```bash
git status --short
```
{% endcode %}

{% code title="List tracked paths" overflow="wrap" %}
```bash
git ls-files
```
{% endcode %}

{% code title="Inspect configured remotes" overflow="wrap" %}
```bash
git remote -v
```
{% endcode %}

{% code title="List branches and tags" overflow="wrap" %}
```bash
git branch -a
git tag --list
```
{% endcode %}

{% code title="Read compact history" overflow="wrap" %}
```bash
git log --all --date=iso-strict --format='%h %ad %an %s' -n 30
```
{% endcode %}

</details>

<details open>

<summary>History and Deleted Content</summary>

{% code title="Follow a renamed configuration file" overflow="wrap" %}
```bash
git log --follow -- config/app.yml
```
{% endcode %}

{% code title="Inspect one historical file" overflow="wrap" %}
```bash
git show 'HEAD~1:config/app.yml'
```
{% endcode %}

{% code title="Find commits changing a literal string" overflow="wrap" %}
```bash
git log --all -S 'API_TOKEN' --oneline -- config/
```
{% endcode %}

{% code title="Search diffs with a regex" overflow="wrap" %}
```bash
git log --all -G '(password|secret|token)' --oneline -- '*.yml' '*.json'
```
{% endcode %}

{% code title="List deleted paths in history" overflow="wrap" %}
```bash
git log --all --diff-filter=D --summary
```
{% endcode %}

Do not add --lost-found when you only want a read-only inventory.

{% code title="Inspect object integrity without recovery writes" overflow="wrap" %}
```bash
git fsck --full --no-reflogs
```
{% endcode %}

</details>

<details open>

<summary>Exposure and Triage</summary>

A reference-like response is a lead; some applications return a generic page for every path.

{% code title="Check a deployed Git metadata URL" overflow="wrap" %}
```bash
curl --include 'https://app.example.test/.git/HEAD'
```
{% endcode %}

{% code title="Compare against a nonexistent metadata path" overflow="wrap" %}
```bash
curl --include 'https://app.example.test/.git/probe-7f53-not-found'
```
{% endcode %}

{% code title="Search current tracked files for secret-shaped assignments" overflow="wrap" %}
```bash
git grep -n -i -E '(api[_-]?key|password|secret)[[:space:]]*[:=]'
```
{% endcode %}

{% code title="Identify embedded submodule locations" overflow="wrap" %}
```bash
git show HEAD:.gitmodules
```
{% endcode %}

{% code title="Record a historical exposure precisely" overflow="wrap" %}
```text
Repository and commit identifier
Affected path and line
Value type, with secret redacted
First and last known exposure
Whether the value was rotated
Current deployment exposure
```
{% endcode %}

</details>
