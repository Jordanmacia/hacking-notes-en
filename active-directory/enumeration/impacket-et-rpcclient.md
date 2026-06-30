---
icon: magnifying-glass
---

# Impacket et rpcclient

### Configuration DNS locale

Sur la machine Linux, on ajoute les résolutions DNS dans `/etc/hosts` :

{% code overflow="wrap" %}
```bash
172.16.0.10 WS01.whoami.local
172.16.0.20 WS02.whoami.local
172.16.0.100 DC01.whoami.local
```
{% endcode %}

Cela permet d’utiliser les noms de machines au lieu des adresses IP.

### Énumération avec rpcclient

Connexion avec un utilisateur du domaine :

{% code overflow="wrap" %}
```bash
rpcclient -U "whoami\user1" WS01.whoami.local
```
{% endcode %}

`rpcclient` permet d’interroger certains services RPC Windows.

Il peut servir à énumérer :

* les utilisateurs ;
* les groupes ;
* certaines informations SAM ;
* certaines informations de domaine selon les droits disponibles.

<figure><img src="../../.gitbook/assets/image (3197).png" alt=""><figcaption></figcaption></figure>

### Énumération avec Impacket

#### samrdump

{% code overflow="wrap" %}
```bash
samrdump.py 'whoami/user2'@WS02.whoami.local
```
{% endcode %}

`samrdump.py` permet d’énumérer les informations SAM accessibles à distance.

<figure><img src="../../.gitbook/assets/image (3198).png" alt=""><figcaption></figcaption></figure>

#### secretsdump

{% code overflow="wrap" %}
```bash
secretsdump.py 'whoami/user2'@WS02.whoami.local
```
{% endcode %}

`secretsdump.py` est plus sensible : il est utilisé pour extraire des secrets ou hashes lorsque l’utilisateur possède les droits nécessaires.

Dans un lab, on peut tester avec un utilisateur ayant des permissions élevées.

### Écouter les sessions avec NetView

{% code overflow="wrap" %}
```bash
netview.py 'whoami/administrador' -target WS01.whoami.local
```
{% endcode %}

Cette commande permet d’observer certaines sessions ou connexions liées à une machine cible.

Ensuite, on peut provoquer une connexion SMB vers la machine :

{% code overflow="wrap" %}
```bash
dir \\WS01\c$
```
{% endcode %}

Si une session est établie, elle peut être visible avec les outils d’énumération.

<figure><img src="../../.gitbook/assets/image (3199).png" alt=""><figcaption></figcaption></figure>
