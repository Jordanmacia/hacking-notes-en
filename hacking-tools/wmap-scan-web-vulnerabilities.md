---
icon: globe
---

# Scan WMAP (vulnérabilités web)

{% hint style="info" %}
WMAP est un plugin de Metasploit conçu pour effectuer des tests de pénétration sur des applications web, en particulier pour découvrir des vulnérabilités spécifiques aux sites web. Il permet de réaliser des scans de sécurité automatisés sur des cibles web.
{% endhint %}

**Connexion à Metasploit :** Contrairement à d'autres outils, WMAP ne nécessite pas une connexion spécifique à Metasploit, il s'intègre directement dans le framework Metasploit pour fonctionner.

#### Lancer un scan WMAP

1. **Charger le module WMAP :** Pour commencer, il est nécessaire de charger le module WMAP dans Metasploit avec la commande suivante :

```
load wmap
```

2. **Créer un site cible :** Vous devez spécifier l'adresse IP ou le domaine du site à tester en utilisant la commande suivante :

```
wmap_sites -a 10.10.10.10 
```

3. **Pointer vers la cible :** Pour définir l'URL du site cible, utilisez la commande suivante, qui configure l'URL pour le scan :

```bash
wmap_target -t http://10.10.10.10/
```

4. **Lancer le scan de tous les modules :** Pour exécuter un scan complet avec tous les modules de WMAP activés, utilisez la commande :

```bash
wmap_run -t
```

* Cette commande démarre le scan en utilisant tous les modules disponibles pour analyser les vulnérabilités de l'application web cible.

```bash
wmap_run -e
```

<figure><img src="../.gitbook/assets/image (621).png" alt=""><figcaption></figcaption></figure>
