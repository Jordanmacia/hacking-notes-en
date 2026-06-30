---
icon: plug
---

# Manipulation de messages WebSocket

### Manipulating WebSocket messages to exploit vulnerabilities

Cette boutique en ligne dispose d’une fonctionnalité de **chat en temps réel** implémentée à l’aide de **WebSockets**.\
Les messages envoyés par l’utilisateur sont affichés instantanément dans le navigateur d’un **agent du support**.\
L’objectif du laboratoire est de **déclencher une popup `alert()`** dans le navigateur de l’agent en manipulant un message WebSocket.

Un champ de chat est disponible sur l’application.

<figure><img src="../../.gitbook/assets/{4BB30044-5EE6-47A0-B6F3-F645051D0B20}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{36CF1F66-78CE-403E-A5F0-FF2734D3448E}.png" alt=""><figcaption></figcaption></figure>

En inspectant le trafic, on constate que les messages sont envoyés via WebSocket sous la forme suivante :

```json
{
    "user":"You",
    "content":"hi"
}
```

**Test de filtrage**

On tente d’envoyer le payload suivant via le chat :

```javascript
<script>alert(0)</script>
```

Résultat observé :\
Le contenu est **échappé côté serveur** et interprété comme du texte :

```javascript
&lt;script&gt;alert(0)&lt;/script&gt;
```

<figure><img src="../../.gitbook/assets/{25FE3FD3-7F35-4E9A-88AF-375EB6C95410}.png" alt=""><figcaption></figcaption></figure>

Cela indique la présence d’un filtrage basique contre les balises `<script>`.

**Contournement du filtrage**

On force alors l’envoi manuel d’un message WebSocket contenant le payload suivant :

```http
<img src=0 onerror=alert(0)>
```

Le message est **forwardé directement** via la requête WebSocket, sans passer par les contrôles habituels de l’interface.

<figure><img src="../../.gitbook/assets/{A183AEF0-146B-4DA5-A143-C3FA4387074B}.png" alt=""><figcaption></figcaption></figure>

Lorsque l’agent du support reçoit le message, le navigateur interprète l’attribut `onerror`, ce qui déclenche :

* l’exécution de `alert(0)`
* l’apparition d’une **fenêtre popup** dans le navigateur de l’agent

<figure><img src="../../.gitbook/assets/{772C48AA-30F3-46DE-AF8D-DBB33B9C5136}.png" alt=""><figcaption></figcaption></figure>
