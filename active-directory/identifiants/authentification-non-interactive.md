---
icon: key
---

# Authentification non interactive

#### Définition

L’authentification non interactive est utilisée après une authentification interactive réussie.

Dans ce cas, l’utilisateur ne saisit pas à nouveau ses identifiants.

Windows réutilise des informations déjà établies pour accéder à des services réseau.

Exemples :

* accès à un partage SMB ;
* connexion à une autre machine ;
* accès à un service distant ;
* utilisation de Kerberos pour demander un ticket de service.

<figure><img src="../../.gitbook/assets/image (3288).png" alt="" width="370"><figcaption></figcaption></figure>

#### Exemple dans le lab

Depuis une session authentifiée, on peut accéder à un partage administratif :

```bash
cd \\WS01\c$
```

Si l’utilisateur possède les droits nécessaires, Windows ne redemande pas forcément les identifiants.

Le système réutilise la session existante et le mécanisme d’authentification réseau, souvent via Kerberos.

{% embed url="https://learn.microsoft.com/en-us/sysinternals/downloads/logonsessions" %}
