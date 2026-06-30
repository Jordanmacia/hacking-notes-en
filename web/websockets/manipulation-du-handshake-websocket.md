---
icon: plug
---

# Manipulation du handshake WebSocket

### Manipulating the WebSocket handshake to exploit vulnerabilities

{% embed url="https://portswigger.net/web-security/websockets/lab-manipulating-handshake-to-exploit-vulnerabilities" %}

Cette boutique en ligne dispose d’une fonctionnalité de chat en temps réel basée sur **WebSockets**.\
Un filtre XSS est présent : il est agressif, mais comporte des failles exploitables.

Un champ de chat permet d’envoyer des messages qui sont affichés en temps réel côté agent de support.

<figure><img src="../../.gitbook/assets/{BD656235-BB53-498B-9FDC-C64F9A2A7784}.png" alt=""><figcaption></figcaption></figure>

#### Test initial du filtre XSS

Lorsque l’on envoie le payload suivant dans le chat :

```javascript
<img src=0 onerror=alert(0)>
```

Le serveur répond avec le message :

* **Attack detected: Event handler**
* La connexion WebSocket est immédiatement **fermée**.

<figure><img src="../../.gitbook/assets/{880823DF-F5A4-4802-9978-933D5A8B289D}.png" alt=""><figcaption></figcaption></figure>

Après un simple rechargement de la page, le message suivant apparaît :

* **This address is blacklisted**

L’adresse IP est donc temporairement bloquée.

<figure><img src="../../.gitbook/assets/{2816FFE2-3D7D-4A5E-B5D4-067DBDF33F7A}.png" alt=""><figcaption></figcaption></figure>

#### Contournement du blacklistage

En ajoutant l’en-tête HTTP suivant lors de l’établissement du handshake WebSocket :

```http
X-Forwarded-For: 0.0.0.0
```

<figure><img src="../../.gitbook/assets/{945882E2-E46A-4509-9A6D-D108717481CB}.png" alt=""><figcaption></figcaption></figure>

Le serveur accepte de nouveau la connexion.\
Pour éviter de devoir l’ajouter manuellement à chaque fois, cet en-tête est configuré de manière **permanente dans le proxy**.

<figure><img src="../../.gitbook/assets/{F1745B76-CF31-4A2D-A7F3-676136BE4FD5}.png" alt=""><figcaption></figcaption></figure>

#### Contournement du filtre XSS

Une fois la connexion rétablie, le payload est légèrement modifié afin de contourner le filtre :

```javascript
<img src=0 OnErrOR=alert`0`>
```

<figure><img src="../../.gitbook/assets/{0C6DB5F8-6777-4263-AAFA-086A9424FF9B}.png" alt=""><figcaption></figcaption></figure>

Ce changement de casse et de syntaxe permet de bypasser la détection.

<figure><img src="../../.gitbook/assets/{46B6F48D-4B77-4AAC-A4B4-F12D6FD070A6}.png" alt=""><figcaption></figcaption></figure>
