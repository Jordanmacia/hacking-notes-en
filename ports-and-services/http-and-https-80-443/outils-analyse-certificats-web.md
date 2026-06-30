---
icon: globe
---

# Outils d'analyse des certificats Web

### Openssl (inspecter le certificat) :

```bash
openssl s_client -connect website.com:443
```

Avec cette commande, nous pouvons inspecter le certificat SSL d'un serveur web. La commande se connecte au serveur sur le port 443 et affiche des informations détaillées sur le certificat SSL, telles que la validité du certificat, la date d'expiration, le type de chiffrement, etc.

### Sslyze (Analyse de sécurité SSL) :

<pre class="language-bash"><code class="lang-bash"><strong>sslyze website.com
</strong></code></pre>

<figure><img src="../../.gitbook/assets/Pasted image 20230809203926.png" alt="" width="563"><figcaption></figcaption></figure>

### Sslscan (Analyse de sécurité SSL) :

```bash
sslscan website.com
```

<figure><img src="../../.gitbook/assets/Pasted image 20230809204125.png" alt=""><figcaption></figcaption></figure>

### Nmap (Vulnérable à Heartbleed) :

1. Dans ce cas, nous utiliserons le script de certification "SSL-Heartbleed"

```bash
nmap --script ssl-heartbleed -p8443 127.0.0.1
```

<div data-full-width="true"><figure><img src="../../.gitbook/assets/Pasted image 20230809204358.png" alt=""><figcaption></figcaption></figure></div>
