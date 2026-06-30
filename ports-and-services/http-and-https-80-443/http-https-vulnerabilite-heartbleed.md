---
icon: globe
---

# HTTP/HTTPS - Vulnérabilité (Heartbleed)

En cas de découverte de la vulnérabilité **Heartbleed** sur un site web, nous pouvons utiliser le script Python suivant :

{% embed url="https://github.com/vulhub/vulhub/blob/master/openssl/CVE-2014-0160/ssltest.py" %}

```bash
python3 ssltest.py 127.0.0.1 -p 8443
```

Si quelque chose comme cela apparaît :

<figure><img src="../../.gitbook/assets/Pasted image 20230809205346.png" alt="" width="563"><figcaption></figcaption></figure>

Nous filtrerions uniquement les chaînes utiles :

```bash
python3 ssltest.py 127.0.0.1 -p 8443 | grep "01 01 01 01 01 01 01 01 01 01 01 01 01 01 01 01" -v
```

Dans ce cas, rien d'utile n'apparaît, mais dans de nombreux cas, nous trouverions des informations précieuses.

<figure><img src="../../.gitbook/assets/Pasted image 20230809205442.png" alt="" width="563"><figcaption></figcaption></figure>
