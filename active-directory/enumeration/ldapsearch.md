---
icon: folder-tree
---

# Recherche LDAP

### Tester l’accès LDAP anonyme

{% code overflow="wrap" %}
```bash
ldapsearch -x -H ldap://172.16.0.100 -b "DC=whoami,DC=local"
```
{% endcode %}

Cette commande tente d’interroger LDAP sans authentification.

Dans beaucoup d’environnements modernes, l’accès anonyme est limité ou désactivé.

### Connexion LDAP avec identifiants

{% code overflow="wrap" %}
```bash
ldapsearch -x -H ldap://172.16.0.100 -D 'WHOAMI\user1' -w 'password' -b "DC=whoami,DC=local"
```
{% endcode %}

Explication :

| Option | Rôle                                |
| ------ | ----------------------------------- |
| `-x`   | Authentification simple             |
| `-H`   | Adresse du serveur LDAP             |
| `-D`   | Identité utilisée pour se connecter |
| `-w`   | Mot de passe                        |
| `-b`   | Base DN de recherche                |

<figure><img src="../../.gitbook/assets/image (3214).png" alt=""><figcaption></figcaption></figure>

### Énumérer les utilisateurs dans `CN=Users`

{% code overflow="wrap" %}
```bash
ldapsearch -x -H ldap://172.16.0.100 -D 'WHOAMI\user1' -w 'password' -b "CN=Users,DC=whoami,DC=local"
```
{% endcode %}

Ici, on cherche dans le conteneur standard `Users`.

### Énumérer une OU

Si les utilisateurs sont dans une unité organisationnelle, on utilise `OU` au lieu de `CN` :

{% code overflow="wrap" %}
```bash
ldapsearch -x -H ldap://172.16.0.100 -D 'WHOAMI\user1' -w 'password' -b "OU=Users,DC=whoami,DC=local"
```
{% endcode %}

Différence importante :

| Élément | Signification                             |
| ------- | ----------------------------------------- |
| `CN`    | Common Name, conteneur ou objet classique |
| `OU`    | Organizational Unit                       |
| `DC`    | Domain Component                          |

### Rechercher un utilisateur précis

{% code overflow="wrap" %}
```bash
ldapsearch -x -H ldap://172.16.0.100 -D 'WHOAMI\user1' -w 'password' -b "CN=user1,CN=Users,DC=whoami,DC=local"
```
{% endcode %}

Cette commande cible directement l’objet `user1`.

<figure><img src="../../.gitbook/assets/image (3215).png" alt=""><figcaption></figcaption></figure>

### Énumérer les ordinateurs

{% code overflow="wrap" %}
```bash
ldapsearch -x -H ldap://172.16.0.100 -D 'WHOAMI\user1' -w 'password' -b "CN=computers,DC=whoami,DC=local"
```
{% endcode %}

Attention : dans Active Directory, le conteneur standard s’appelle généralement `CN=Computers`.

### Énumérer le groupe Administrateurs intégré

{% code overflow="wrap" %}
```bash
ldapsearch -x -H ldap://172.16.0.100 -D 'WHOAMI\user1' -w 'password' -b "CN=Administradores,CN=Builtin,DC=whoami,DC=local"
```
{% endcode %}

Cette commande cible le groupe local intégré `Administradores` dans le conteneur `Builtin`.

<figure><img src="../../.gitbook/assets/image (3216).png" alt=""><figcaption></figcaption></figure>

### Trouver le DN d’un utilisateur

```bash
ldapsearch -x -H ldap://172.16.0.100 -D 'WHOAMI\user1' -w 'password' -b "CN=user1,CN=Users,DC=whoami,DC=local" | grep dn
```

Exemple de résultat :

```bash
CN=user1,CN=Users,DC=whoami,DC=local
```

* Le **DN**, ou **Distinguished Name**, est le chemin LDAP complet de l’objet.
