---
icon: ticket
---

# Énumération d’utilisateurs avec Kerberos

### Objectif

Kerberos peut être utilisé pour vérifier si des utilisateurs existent dans le domaine.

Cette technique est utile car le KDC peut répondre différemment selon que l’utilisateur existe ou non.

{% embed url="https://github.com/ropnop/kerbrute" %}

### Création d’une liste d’utilisateurs

On crée un fichier :

{% code overflow="wrap" %}
```bash
user1
user2
test1
Administrator
Administrador
jordan
carlos
```
{% endcode %}

### Énumération avec Kerbrute

On utilise `kerbrute` pour vérifier les utilisateurs valides :

{% code overflow="wrap" %}
```bash
kerbrute userenum -d whoami.local --dc dc01.whoami.local usernames.txt
```
{% endcode %}

Résultat dans le lab :

```
user1
user2
Administrador
```

Cela signifie que ces comptes existent dans le domaine.

<figure><img src="../../.gitbook/assets/{215733D8-485D-40FF-84C3-034CCFA5C616}.png" alt=""><figcaption></figcaption></figure>
