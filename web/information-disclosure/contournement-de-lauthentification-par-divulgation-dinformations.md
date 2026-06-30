---
icon: eye
---

# Contournement de l’authentification par divulgation d’informations

### Authentication bypass via information disclosure

{% embed url="https://portswigger.net/web-security/information-disclosure/exploiting/lab-infoleak-authentication-bypass" %}

L’interface d’administration de l’application comporte un mécanisme de contournement de l’authentification. Celui-ci repose sur un en-tête HTTP personnalisé utilisé par le front-end, mais inconnu a priori.\
Pour résoudre le laboratoire, il faut identifier le nom de cet en-tête, l’utiliser pour contourner l’authentification, accéder à l’interface d’administration et supprimer l’utilisateur **carlos**.

**Accès initial à l’interface d’administration**

Une tentative d’accès direct à la page d’administration via la route `/admin` retourne le message suivant :

> _Admin interface only available to local users_

Cela indique que l’accès est restreint aux requêtes provenant de l’hôte local.

<figure><img src="../../.gitbook/assets/image (204).png" alt=""><figcaption></figcaption></figure>

**Divulgation d’informations via la méthode TRACE**

En envoyant une requête HTTP avec la méthode `TRACE` vers `/admin`, le serveur renvoie davantage d’en-têtes que nécessaire.

```bash
TRACE /admin
```

<figure><img src="../../.gitbook/assets/image (205).png" alt=""><figcaption></figcaption></figure>

Parmi ces informations, un en-tête personnalisé est révélé :

```bash
X-Custom-Ip-Authorization
```

Cet en-tête est utilisé par le front-end pour déterminer si la requête provient d’un utilisateur local.

**Contournement de l’authentification**

En ajoutant l’en-tête suivant à une requête vers `/admin` :

```bash
X-Custom-Ip-Authorization: 127.0.0.1
```

<figure><img src="../../.gitbook/assets/image (206).png" alt=""><figcaption></figcaption></figure>

le serveur considère la requête comme locale.\
L’interface d’administration devient alors accessible sans authentification supplémentaire.

**Exploitation finale**

Une fois connecté au panneau d’administration, il est possible de supprimer l’utilisateur ciblé en accédant à l’URL suivante :

```bash
/admin/delete?username=carlos
```
