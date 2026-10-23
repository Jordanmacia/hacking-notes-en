---
hidden: true
icon: microsoft
---

# Intelligence

{% embed url="https://app.hackthebox.com/machines/Intelligence" %}

{% hint style="warning" %}
**Skills**

*
{% endhint %}

## Reconnaissance

espace de travail&#x20;

```bash
mkdir {nmap,content,scripts,exploit}

ping -c 1 10.129.95.154
```

<figure><img src="../../.gitbook/assets/image (1884).png" alt=""><figcaption></figcaption></figure>

escaneo de peurtos

```bash
nmap -p- --open -sS -n -Pn --min-rate 5000 -vvv 10.129.95.154 -oG allPorts
```

<figure><img src="../../.gitbook/assets/image (1885).png" alt=""><figcaption></figcaption></figure>

y la version de los puertos

```bash
nmap -sCV -p53,80,88,135,139,389,445,464,593,636,3268,3269,9389,49667,49691,49692,49711,49725,49744 10.129.95.154 -oN targeted
```

...
