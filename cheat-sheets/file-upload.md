---
title: File Upload
description: >-
  Multipart upload probes for filename validation, declared media types, content inspection, and retrieval behavior.
icon: file-arrow-up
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

# File Upload

## File Upload — Cheat Sheet

{% hint style="info" %}
**What is File Upload?**

File upload flaws arise when an application stores or serves user-supplied files with unsafe names, content, permissions, or handlers. Acceptance is only the first step: retrieval location, response headers, and server-side processing determine the real effect.
{% endhint %}

<details open>

<summary>Multipart and Filename Controls</summary>

{% code title="Upload a harmless text marker" overflow="wrap" %}
```bash
curl -i 'https://app.example/api/upload' -b session.txt -F 'file=@marker.txt;type=text/plain'
```
{% endcode %}

Use a local file containing a unique marker, then record its storage identifier and retrieval URL.

{% code title="Override the multipart filename" overflow="wrap" %}
```bash
curl -i 'https://app.example/api/upload' -b session.txt -F 'file=@marker.txt;filename=marker.txt.jpg;type=image/jpeg'
```
{% endcode %}

The multipart filename and media type are client controlled. A JPEG label does not create a JPEG.

{% code title="Compare filename normalization" overflow="wrap" %}
```text
marker.jpg
marker.JPG
marker.jpg.txt
marker.txt.jpg
marker.jpg.
filename="marker.jpg "
```
{% endcode %}

Acceptance depends on the validation and storage platform. Trailing dots and spaces have platform-specific behavior.

{% code title="Probe executable extension handling" overflow="wrap" %}
```text
marker.php
marker.phtml
marker.aspx
marker.jsp
```
{% endcode %}

A filename is not proof of execution. First check accepted extensions and serving location.

</details>

<details open>

<summary>Content and Parser Controls</summary>

{% code title="Inspect real file type locally" overflow="wrap" %}
```bash
file marker.jpg
exiftool marker.jpg
```
{% endcode %}

Use a genuine image baseline to distinguish content validation from extension checks.

{% code title="Test an inert PHP execution marker" overflow="wrap" %}
```php
<?php echo "upload-execution-marker"; ?>
```
{% endcode %}

If a permitted upload is interpreted as PHP, the output marker demonstrates code interpretation without accepting commands.

{% code title="Compare magic bytes with complete structure" overflow="wrap" %}
```text
GIF89a
```
{% endcode %}

A signature prefix alone is not a valid image. Check whether the application actually decodes and re-encodes the file.

{% code title="Probe active SVG rendering" overflow="wrap" %}
```xml
<svg xmlns="http://www.w3.org/2000/svg" onload="alert('upload-marker')"><text y="20">Upload marker</text></svg>
```
{% endcode %}

Execution depends on how the SVG is embedded or navigated to, its origin, CSP, and download headers.

</details>

<details open>

<summary>Storage and Retrieval</summary>

{% code title="Inspect serving headers" overflow="wrap" %}
```bash
curl -i 'https://app.example/uploads/FILE_ID'
```
{% endcode %}

Check Content-Type, Content-Disposition, X-Content-Type-Options, and whether files share the application's origin.

{% code title="Check file ownership" overflow="wrap" %}
```bash
curl -i 'https://app.example/uploads/FILE_B' -b account-a.txt
```
{% endcode %}

Use two test accounts to compare authorization on upload, metadata, and download endpoints.

{% code title="Check a traversal-shaped filename" overflow="wrap" %}
```text
Content-Disposition: form-data; name="file"; filename="../upload-marker.txt"
```
{% endcode %}

Observe the final stored name. A rewritten basename indicates normalization; do not infer traversal from acceptance.

{% code title="Compare duplicate filenames" overflow="wrap" %}
```bash
curl -i 'https://app.example/api/upload' -b account-a.txt -F 'file=@marker.txt;filename=upload-marker.txt'
curl -i 'https://app.example/api/upload' -b account-b.txt -F 'file=@marker.txt;filename=upload-marker.txt'
```
{% endcode %}

Check whether unique storage keys prevent unintended overwrites across accounts.

</details>

