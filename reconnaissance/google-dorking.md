---
description: >-
  Google Dorking techniques for finding indexed sensitive files, exposed panels,
  backups, leaks, and public information during reconnaissance.
icon: google
---

# Google Dorking

Google Dorking uses advanced search operators to find indexed files, exposed admin panels, backups, credentials, logs, and other sensitive information.

{% hint style="info" %}
There are a wide variety of methods for discovering information exposed on websites via Google. Here is a series of examples and techniques useful for this type of research:
{% endhint %}

## Methodology

The maintained catalog of Google dorking and website research tools is available in [Websites and Infrastructure](../hacking-tools/osint-and-research-tools/websites-and-infrastructure.md). Use this page for query patterns and investigation workflow.

Some examples:

* `site:website.com`: displays only pages belonging to this domain.
* `website.com filetype:txt`: searches for files in the `.txt` format.
* `intext:website.com`: all pages containing these words.

* `inurl:wp-config.php.txt`
* `inurl:/view/index.shtml`
* `intitle:"Index of" intext:"parent directory" "sensitive_info.txt"`
