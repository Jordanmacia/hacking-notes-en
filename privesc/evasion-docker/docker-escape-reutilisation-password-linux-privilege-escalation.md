---
icon: docker
---

# Évasion Docker (réutilisation du mot de passe) - Élévation de privilèges Linux

### Évasion Docker :

Nous observons que l’adresse IP n'est pas celle de la machine (IP machine : 10.10.11.130 ; IP conteneur Docker : 172.19.0.2).

<div data-full-width="true"><figure><img src="../../.gitbook/assets/image (1298).png" alt=""><figcaption></figcaption></figure></div>

Nous allons scanner les ports de manière manuelle, puisque `nmap` n'est pas installé sur la passerelle (172.19.0.1) :

```bash
for PORT in {0..1000}; do timeout 1 bash -c "</dev/tcp/172.19.0.1/$PORT
&>/dev/null" 2>/dev/null && echo "port $PORT is open"; done
```

Nous observons que le port 22 est ouvert (en interne), donc nous pouvons nous connecter par SSH.

```bash
for PORT in {0..1000}; do timeout 1 bash -c "</dev/tcp/172.19.0.1/$PORT&>/dev/null" 2>/dev/null && echo "port $PORT is open"; done
```

<figure><img src="../../.gitbook/assets/image (1299).png" alt=""><figcaption></figcaption></figure>

Si nous essayons de nous connecter avec le compte root en utilisant le mot de passe `superadministrator`, nous ne pouvons pas nous connecter, mais avec `augustus`, nous réussissons à obtenir un shell.

<figure><img src="../../.gitbook/assets/image (1300).png" alt=""><figcaption></figcaption></figure>
