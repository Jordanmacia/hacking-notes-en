---
hidden: true
icon: linux
---

# Builder

{% embed url="https://app.hackthebox.com/machines/builder" %}

{% hint style="warning" %}
**Skills**

*
{% endhint %}

## Reconnaissance

espace de travail.

{% code overflow="wrap" %}
```bash
mkdir {nmap,content,script,exploit}

ping -c 1 10.129.230.220
```
{% endcode %}



scan nmap

{% code overflow="wrap" %}
```bash
nmap -p- --open -n -Pn --min-rate 5000 -vvv 10.129.230.220 -oG allPorts
```
{% endcode %}

port 22,8080



scan version&#x20;

{% code overflow="wrap" %}
```bash
nmap -sCV -p22,8080 10.129.230.220 -oN targeted
```
{% endcode %}

