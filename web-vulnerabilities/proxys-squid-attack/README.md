---
icon: shield-halved
hidden: true
noIndex: true
noRobotsIndex: true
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

# Squid Proxy Attacks

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-shield-halved" style="color:$primary;">:shield-halved:</i></h3></td><td><h4>Proxy Squid - Techniques</h4></td><td></td><td><a href="proxys-squid-techniques-pentesting-web.md">proxys-squid-techniques-pentesting-web.md</a></td></tr></tbody></table>

{% hint style="info" %}
The **exploitation of proxys Squid** concerne the exploitation de vulnerabilities in the server proxy Squid, telthe that of errors de configuration ou of security flaws in the code. The attackers can intercepter of communications, contourner of access controls ou provoquer of dénis de service. The protection passe par the mise to jour regular de Squid, a configuration correcte of ACL et a surveillance of logs to détecter of suspicious activity.
{% endhint %}

Pour faire cethe we pourrait simplement essayer d'utiliser of extensions de navigateur comme [**FoxyProxy** ](https://getfoxyproxy.org/)ou from the **console** en utilisant the commande 'curthe :

```bash
curl --proxy http://10.10.11.131:3128 http://<ip>:<port>
```

<figure><img src="../../.gitbook/assets/Pasted image 20231022224146.png" alt="" width="563"><figcaption></figcaption></figure>

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="proxys-squid-techniques-pentesting-web.md">proxys-squid-techniques-pentesting-web.md</a></td></tr></tbody></table>
