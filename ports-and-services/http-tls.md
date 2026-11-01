---
title: "80/443 - HTTP & TLS"
description: "Web service identification, virtual hosts, content discovery and TLS inspection."
icon: shield-halved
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
  tags:
    visible: false
---

# 80/443 - HTTP & TLS

<p><i class="fa-shield-halved" style="color:red;">:shield-halved:</i> <strong>80 / 443 TCP</strong></p>

<details open>

<summary>Identify the service</summary>

{% code title="Inspect HTTP listeners" overflow="wrap" %}
```bash
TARGET=192.0.2.10
HOST=app.lab.example

nmap -sV -p 80,443,8000,8080,8443 --script http-title,http-headers "$TARGET"
```
{% endcode %}

{% code title="Read an HTTP response through the intended virtual host" overflow="wrap" %}
```bash
curl -sS -D - -H "Host: $HOST" "http://$TARGET/" -o /dev/null
```
{% endcode %}

</details>

<details open>

<summary>Virtual hosts and content</summary>

{% code title="Discover HTTP virtual hosts" overflow="wrap" %}
```bash
ffuf -u "http://$TARGET/" -H "Host: FUZZ.lab.example" -w subdomains.txt -ac
```
{% endcode %}

{% code title="Discover paths in a known virtual host" overflow="wrap" %}
```bash
ffuf -u "http://$TARGET/FUZZ" -H "Host: $HOST" -w paths.txt -ac
```
{% endcode %}

Confirm hits against an impossible hostname/path to catch default sites, soft-404s and login redirects.

</details>

<details open>

<summary>HTTPS routing and certificates</summary>

{% code title="Match the target IP, Host header and TLS SNI" overflow="wrap" %}
```bash
curl --resolve "$HOST:443:$TARGET" --cacert lab-ca.pem -i "https://$HOST/"
```
{% endcode %}

{% code title="Read certificate names and validity" overflow="wrap" %}
```bash
openssl s_client -connect "$TARGET:443" -servername "$HOST" </dev/null 2>/dev/null | openssl x509 -noout -subject -issuer -dates -ext subjectAltName
```
{% endcode %}

{% code title="Inspect TLS protocols and ciphers" overflow="wrap" %}
```bash
sslscan "$HOST:443"
```
{% endcode %}

Resolve `$HOST` to the target for hostname-based tools. Omit `--cacert` when the system trust store already trusts the issuer.

</details>
