---
icon: magnifying-glass
---

# Pywerview

### Objectif

**Pywerview** est une alternative en Python à PowerView.

Il permet d’effectuer de l’énumération Active Directory depuis Linux.

### Obtenir les contrôleurs de domaine

{% code overflow="wrap" %}
```bash
pywerview get-netdomaincontroller -u user1 --dc-ip 172.16.0.100 -p 'password'
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3217).png" alt=""><figcaption></figcaption></figure>

### Obtenir les utilisateurs

{% code overflow="wrap" %}
```bash
pywerview get-netuser -u user1 --dc-ip 172.16.0.100 -p 'password'
```
{% endcode %}

### Obtenir les groupes

{% code overflow="wrap" %}
```bash
pywerview get-netgroup -u user1 --dc-ip 172.16.0.100 -p 'password'
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3219).png" alt="" width="563"><figcaption></figcaption></figure>
