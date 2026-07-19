---
description: >-
  Web fuzzing methodology for discovering hidden directories, files, extensions,
  parameters, and exposed resources with tools such as Gobuster and Wfuzz.
icon: folder-open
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
    visible: false
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
---

# Web Fuzzing

Web fuzzing helps discover hidden directories, files, extensions, parameters, virtual hosts, and exposed resources during web application reconnaissance.

{% hint style="info" %}
There are many tools and methods for discovering directories and files on websites, either from the command line or through online resources. Here are the main approaches and the most useful tools:
{% endhint %}

## Gobuster:

> Gobuster is a fast and effective tool for performing brute force attacks on website directories and files.

### **Directories only:**

```bash
gobuster dir -u http://website.com/ -w /usr/share/SecLists/Discovery/Web-Content/directory-list-2.3-medium.txt -t 100
```

* **-u**: URL of the target site.
* **-w**: Path of the file containing the list of keywords (wordlist).
* **-t**: Number of threads used for searching.

### **Files with specific extensions:**

```bash
gobuster dir -u http://website.com/ -w /usr/share/SecLists/Discovery/Web-Content/quickhits.txt -t 100 -x html,php,txt
```

* **-x**: Specifies the extensions to search for.

### **Add specific filters to responses:**

* **-hh**: Filter by body size in bytes.
* **-hc**: Excludes responses with specific status codes (for example, 404).

<figure><img src="../.gitbook/assets/image (1080).png" alt=""><figcaption></figcaption></figure>

## Wfuzz:

> Wfuzz allows for advanced and configurable searches via brute force attacks, whether for directories or parameters in URLs.

### **Directories only:**

```bash
wfuzz -c -t 100 -w /usr/share/SecLists/Discovery/Web-Content/directory-list-2.3-medium.txt http://website.com/FUZZ
```

* **-c**: Shows output in color.
* **FUZZ**: Indicates where the keywords will be injected.

### **Files with specific extensions:**

```bash
wfuzz -c -t 100 -w /usr/share/SecLists/Discovery/Web-Content/quickhits.tx -z list,html-txt-php http://website.com/
```

* **-z**: Defines additional extensions to use in the search (list allows you to define multiple extensions).

### **Dynamic parameter values ​​(`?product_id=`) :**

```bash
wfuzz -c -t 100 -z range,1-200000 'http://website.com/shop/buy/detail?product_id=FUZZ'
```

* **-z range,1-200000**: Performs a brute force attack with a number range of 1 to 200,000.

<figure><img src="../.gitbook/assets/image (1079).png" alt=""><figcaption></figcaption></figure>

## **Additional Methods:**

### Public-source discovery:

If you prefer visual public-source methods, use the maintained catalog in [OSINT and Research Tools](../hacking-tools/osint-and-research-tools/README.md).
