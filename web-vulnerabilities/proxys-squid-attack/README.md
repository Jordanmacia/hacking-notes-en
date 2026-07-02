---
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
    visible: false
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
---

# Attaque de proxy Squid

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-shield-halved" style="color:$primary;">:shield-halved:</i></h3></td><td><h4>Proxy Squid - Techniques - Test d'intrusion Web</h4></td><td></td><td><a href="proxys-squid-techniques-pentesting-web.md">proxys-squid-techniques-pentesting-web.md</a></td></tr></tbody></table>

{% hint style="info" %}
L'**exploitation des proxys Squid** concerne l'exploitation de vulnérabilités dans le serveur proxy Squid, telles que des erreurs de configuration ou des failles de sécurité dans le code. Les attaquants peuvent intercepter des communications, contourner des contrôles d'accès ou provoquer des dénis de service. La protection passe par la mise à jour régulière de Squid, une configuration correcte des ACL et une surveillance des journaux pour détecter des activités suspectes.
{% endhint %}

Pour faire cela on pourrait simplement essayer d'utiliser des extensions de navigateur comme [**FoxyProxy** ](https://getfoxyproxy.org/)ou depuis la **console** en utilisant la commande 'curl':

```bash
curl --proxy http://10.10.11.131:3128 http://<ip>:<port>
```

<figure><img src="../../.gitbook/assets/Pasted image 20231022224146.png" alt="" width="563"><figcaption></figcaption></figure>

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="proxys-squid-techniques-pentesting-web.md">proxys-squid-techniques-pentesting-web.md</a></td></tr></tbody></table>
