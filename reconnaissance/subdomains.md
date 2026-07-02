---
description: >-
  Subdomain enumeration techniques for discovering public DNS records,
  certificate transparency entries, indexed hosts, and exposed infrastructure.
icon: earth-europe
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

# Subdomains

Subdomain enumeration expands the target attack surface by discovering public hosts, DNS records, virtual hosts, certificate transparency entries, and indexed infrastructure.

{% hint style="info" %}
There are various techniques for discovering the subdomains associated with a website. These techniques can be performed using online tools or directly from the console, and vary depending on the objectives and available resources. Here are several tools you can use for this task, with detailed example commands.
{% endhint %}

## Gobuster:

> Gobuster is a very popular tool for quickly discovering subdomains by performing DNS queries on a website. It uses a list of words to test different combinations of subdomains. Here is an example of its use on the command line:

```bash
gobuster vhost -u https://website.com --append-domain -w /usr/share/SecLists/Discovery/DNS/subdomains-top1million-110000.txt -t 100
```

* **-u**: Specifies the URL of the target website.
* **-w**: Sets the word file path to use for testing subdomains.
* **-t**: Sets the number of threads (in this case, 100), which increases the search speed.
* /| grep -v "403": ignore HTTP 403 responses.

<figure><img src="../.gitbook/assets/image (1081).png" alt=""><figcaption></figcaption></figure>

## Wfuzz:

> Wfuzz is another fuzzing tool that allows you to test different subdomains by exploiting HTTP responses. To search for subdomains, use the following command:

```bash
wfuzz -c -t 100 -w /usr/share/SecLists/Discovery/DNS/subdomains-top1million-5000.txt -H "Host: FUZZ.website.com" https://website.com
```

* **-c**: activates colored mode for better readability of results.
* **-t 20**: sets the number of simultaneous threads (here, 20) to speed up the process.
* **-H "Host: FUZZ.website.com"**: replace "FUZZ" with each value in the list to test possible subdomains.
* **--hc=404**: ignore HTTP 404 responses.

<figure><img src="../.gitbook/assets/image (1082).png" alt=""><figcaption></figcaption></figure>

## **Sublist3r**

> Sublist3r is a Python tool designed to enumerate website subdomains using OSINT. It uses many search engines such as Google, Yahoo, Bing, Baidu and Ask, and other sources like Netcraft, Virustotal, ThreatCrowd, DNSdumpster and ReverseDNS1.

* **Sublist3r**: Tool for enumerating subdomains, for example:/
  `sublist3r -d website.com`

<figure><img src="../.gitbook/assets/image (622).png" alt="" width="518"><figcaption></figcaption></figure>

## Google Dorks:

> Google Dorks are special queries that allow you to use Google to find specific information. To discover the subdomains of a website, you can use the following query:

```makefile
site:*.website.com
```

This command will display all indexed subdomains of **website.com** using Google's index. This technique is particularly useful for quickly obtaining a list of publicly accessible subdomains.

<figure><img src="../.gitbook/assets/{AA38A940-2299-4F46-B65F-FC7056F8DA2A}.png" alt=""><figcaption></figcaption></figure>

## DNSDumpster:

> [DNSDumpster ](https://dnsdumpster.com/) is a free online tool used to collect information about a website's Domain Name System (DNS). It is particularly useful in penetration testing (pentesting) to obtain information about an organization's network infrastructure. Using DNSDumpster, you can access details of a domain's public DNS records and discover key infrastructure components such as:

* The servers.
* Subdomains.
* The associated IP addresses.
* Other network services.

<figure><img src="../.gitbook/assets/{DBF2DD2D-392C-4C3E-AAD8-6F31141AFD5F}.png" alt=""><figcaption></figcaption></figure>

## **Phonebook :**

> Vous pouvez utiliser [**Phonebook** ](https://phonebook.cz/) to directly search for subdomains or domains related to a business or website. This service provides details about the target organization's public online resources.
