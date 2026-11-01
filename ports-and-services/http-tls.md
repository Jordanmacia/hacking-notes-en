---
title: "HTTP & TLS Cheat Sheet: Enumeration, Access and Attack Paths"
description: "Identify the web service, route requests to the correct virtual host, discover exposed content, and inspect TLS before moving into vulnerability-specific testing."
icon: globe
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

**Default ports:** 80/443 TCP; also inspect detected HTTP services on alternate ports

Identify the web service, route requests to the correct virtual host, discover exposed content, and inspect TLS before moving into vulnerability-specific testing.

## Quick start

{% code title="Bash variables" overflow="wrap" %}
```bash
TARGET=192.0.2.10
HOST=app.lab.example
BASE="https://$HOST"
```
{% endcode %}


{% code title="Identify common web listeners" overflow="wrap" %}
```bash
nmap -sV -p 80,443,8000,8080,8443 --script http-title,http-headers "$TARGET"
```
{% endcode %}


<details open>

<summary>Virtual hosts and response baselines</summary>

{% code title="Send a GET to a specific IP with matching Host and TLS SNI" overflow="wrap" %}
```bash
curl --resolve "$HOST:443:$TARGET" --cacert lab-ca.pem -sS -D - "$BASE/" -o /dev/null
```
{% endcode %}


Use the system trust store by omitting `--cacert` when appropriate. For an HTTP-only listener, set `BASE="http://$TARGET"` and use `-H "Host: $HOST"`. Record status, Location, cookies and response size.

{% code title="Enumerate HTTP virtual hosts against an IP" overflow="wrap" %}
```bash
ffuf -u "http://$TARGET/" -H "Host: FUZZ.lab.example" -w subdomains.txt -ac
```
{% endcode %}


A changed status or body is a lead, not proof of a distinct site. Confirm promising names manually.

</details>

<details open>

<summary>Content, backups and supported methods</summary>

{% code title="Find paths on the resolved HTTP virtual host" overflow="wrap" %}
```bash
ffuf -u "http://$TARGET/FUZZ" -H "Host: $HOST" -w paths.txt -ac
```
{% endcode %}


Include a short list of configuration, backup and source-control paths relevant to the detected stack. Check candidates individually; soft-404 pages and login redirects produce false positives.

{% code title="Inspect advertised HTTP methods" overflow="wrap" %}
```bash
curl --resolve "$HOST:443:$TARGET" --cacert lab-ca.pem -i -X OPTIONS "$BASE/"
```
{% endcode %}


An Allow header describes advertised behavior. A write or upload capability still needs a successful operation against a specific resource.

</details>

<details open>

<summary>Certificates and TLS posture</summary>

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


Resolve the hostname to the target before running hostname-based tools. Certificate inspection is not certificate-chain verification; self-signed certificates and an old banner alone do not establish exploitation.

{% code title="Check Heartbleed only when the deployment warrants it" overflow="wrap" %}
```bash
nmap -p 443 --script ssl-heartbleed "$TARGET"
```
{% endcode %}


Heartbleed is a specific TLS implementation flaw. Keep the general TLS assessment separate from vulnerability-specific probes.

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
