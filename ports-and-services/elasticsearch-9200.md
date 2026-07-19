---
icon: chart-simple
description: Elasticsearch index enumeration, data exposure review, keyword filtering, and base64 credential recovery.
layout:
  description:
    visible: false
---

# Elasticsearch - 9200

{% hint style="info" %}
Elasticsearch is a real-time search and analytics engine used to quickly index and search large volumes of data. It integrates into the ELK stack to provide advanced data visualization and analysis capabilities.
{% endhint %}

### Elasticsearch - Information Leak

#### Port 9200 hosts Elasticsearch version 6.4.2.

<figure><img src="../.gitbook/assets/image (2346).png" alt="" width="563"><figcaption></figcaption></figure>

<figure><img src="../.gitbook/assets/image (2342).png" alt=""><figcaption></figcaption></figure>

Accessing the `/_cat/indices?` URL returns a list of indices with their UUIDs. To extract the contents of an index, use the following URL:

`http://haystack.htb:9200/<index>/_search?pretty=true&size=1000`

<figure><img src="../.gitbook/assets/image (2350).png" alt=""><figcaption></figcaption></figure>

**Data Filtering with Curl**

Using the `quotes` index and filtering on the challenge keyword, relevant information is found:

```bash
curl -s -X GET "http://haystack.htb:9200/quotes/_search?pretty=true&size=1000" | jq | grep -Ei "clave"
```

<figure><img src="../.gitbook/assets/image (2351).png" alt=""><figcaption></figcaption></figure>

**Decoding Base64 Encoded Strings**

Two base64-encoded strings are recovered. Decoding them reveals the credentials:

```bash
echo -n "cGFzczogc3BhbmlzaC5pcy5rZXk=" | base64 -d; echo
echo -n "dXNlcjogc2VjdXJpdHkg" | base64 -d; echo
```

<figure><img src="../.gitbook/assets/image (2347).png" alt=""><figcaption></figcaption></figure>

**User:** `security`/
**Password:** `spanish.is.key`
