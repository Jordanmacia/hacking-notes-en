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

## Pentest-tools:

> To find confidential information exposed on Google, we can use the **Pentest-tools** website, which offers different **Dorks**. Just enter the website name, and the tool automatically applies the necessary filters.

Some examples:

* `site:website.com`: displays only pages belonging to this domain.
* `website.com filetype:txt`: searches for files in the `.txt` format.
* `intext:website.com`: all pages containing these words.

<figure><img src="../.gitbook/assets/{F893D637-54E4-4ACD-A283-A2E9B7C369A1}.png" alt=""><figcaption></figcaption></figure>

## Exploit-db:

> To obtain confidential information via Google, the **Exploit-db** site offers a variety of **Dorks**. These allow us to introduce a website and automatically apply filters according to our needs. These Dorks help us locate information exposed on Google more accurately and efficiently.

Some examples:

* `inurl:wp-config.php.txt`
* `inurl:/view/index.shtml`
* `intitle:"Index of" intext:"parent directory" "sensitive_info.txt"`

<figure><img src="../.gitbook/assets/{B3804FB6-ADFF-4144-93B4-52A37DA3A860}.png" alt=""><figcaption></figcaption></figure>

## Dorksearch

> A great tool for exploring **Dorks** is [**Dorksearch.com**](https://dorksearch.com/). This website facilitates advanced searches using **Google Dorks** to find sensitive information exposed on websites more efficiently. Just enter the search term, and the site automatically applies the appropriate filters to get the results you want.

<figure><img src="../.gitbook/assets/{CCC8F6B7-3827-4D9C-BE99-1E56C53F7398}.png" alt=""><figcaption></figcaption></figure>
