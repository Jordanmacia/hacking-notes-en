---
title: "HTTP and TLS Cheat Sheet: Virtual Hosts, Content and Certificates"
description: "HTTP service discovery, virtual hosts, exposed files, response analysis and TLS configuration."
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
# HTTP & TLS

<p><i class="fa-shield-halved" style="color:red;">:shield-halved:</i> <strong>80 / 443 TCP</strong></p>

**Port details:** 80/443 TCP; also inspect detected HTTP services on alternate ports

## Quick start

{% code title="Identify common web listeners" overflow="wrap" %}
```bash
TARGET=192.0.2.10
HOST=app.lab.example
BASE="https://$HOST"

nmap -sV -p 80,443,8000,8080,8443 --script http-title,http-headers "$TARGET"
```
{% endcode %}


<details open>

<summary>Virtual hosts and response baselines</summary>

Resolve `$HOST` to the target. Omit `--cacert` for system-trusted certificates. For HTTP, use `http://$TARGET` plus the Host header. Compare status, redirects and response size; confirm virtual-host hits manually.

{% code title="Send a GET to a specific IP with matching Host and TLS SNI" overflow="wrap" %}
```bash
curl --resolve "$HOST:443:$TARGET" --cacert lab-ca.pem -sS -D - "$BASE/" -o /dev/null
```
{% endcode %}

{% code title="Enumerate HTTP virtual hosts against an IP" overflow="wrap" %}
```bash
ffuf -u "http://$TARGET/" -H "Host: FUZZ.lab.example" -w subdomains.txt -ac
```
{% endcode %}

</details>

<details open>

<summary>Content, backups and supported methods</summary>

Use a focused path list for the detected stack. Compare an impossible path to catch soft-404s. An Allow header advertises methods; test the specific resource to establish write access.

{% code title="Find paths on the resolved HTTP virtual host" overflow="wrap" %}
```bash
ffuf -u "http://$TARGET/FUZZ" -H "Host: $HOST" -w paths.txt -ac
```
{% endcode %}

{% code title="Inspect advertised HTTP methods" overflow="wrap" %}
```bash
curl --resolve "$HOST:443:$TARGET" --cacert lab-ca.pem -i -X OPTIONS "$BASE/"
```
{% endcode %}

</details>

<details open>

<summary>Certificates and TLS posture</summary>

Certificate names provide reconnaissance; inspection alone does not verify the chain. Match vulnerability probes to the deployment: neither an old banner nor a self-signed certificate proves exploitation.

{% code title="Read certificate names and validity with SNI" overflow="wrap" %}
```bash
openssl s_client -connect "$TARGET:443" -servername "$HOST" </dev/null 2>/dev/null | openssl x509 -noout -subject -issuer -dates -ext subjectAltName
```
{% endcode %}

{% code title="Check protocols and ciphers on the resolved hostname" overflow="wrap" %}
```bash
sslscan "$HOST:443"
```
{% endcode %}

{% code title="Check Heartbleed only when the deployment warrants it" overflow="wrap" %}
```bash
nmap -p 443 --script ssl-heartbleed "$TARGET"
```
{% endcode %}

</details>

## Troubleshooting

| Symptom | Check next |
| --- | --- |
| Wrong site or certificate | Check Host routing, SNI, redirects and hostname resolution. |
| All paths appear to exist | Compare an impossible path; tune filters against the response baseline. |
| curl fails before HTTP | Inspect trust, certificate names and TLS negotiation before changing request payloads. |

## References and next steps

- [curl options](https://curl.se/docs/manpage.html)
- [ffuf upstream examples](https://github.com/ffuf/ffuf)
- [sslscan upstream](https://github.com/rbsec/sslscan)
- [Nmap Heartbleed check](https://nmap.org/nsedoc/scripts/ssl-heartbleed.html)
- [Virtual-host and web discovery: Usage](../hackthebox/linux-easy/usage-hackthebox-writeup.md)
- [Web vulnerability labs](../web/README.md)
