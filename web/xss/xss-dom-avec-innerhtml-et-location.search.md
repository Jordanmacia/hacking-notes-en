---
icon: code
---

# XSS DOM avec innerHTML et location.search

### DOM XSS in innerHTML sink using source location.search

{% embed url="https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-innerhtml-sink" %}

Vulnérabilité DOM XSS dans la fonctionnalité de recherche du blog. Le code récupère la valeur de `location.search` et l’insère directement dans le DOM via `innerHTML`, permettant l’injection et l’exécution de JavaScript quand la valeur provient de l’URL.

<figure><img src="../../.gitbook/assets/{444963A0-370C-4F85-93C2-2326197EB4F0}.png" alt=""><figcaption></figcaption></figure>

**Extrait du code observé**

```javascript
function doSearchQuery(query) {
    document.getElementById('searchMessage').innerHTML = query;
}
var query = (new URLSearchParams(window.location.search)).get('search');
if(query) {
    doSearchQuery(query);
}
```

**Payloads essayés**

* Payload simple (non interprété) :\
  `<script>alert("xss")</script>`
* Test d’insertion d’un élément image :\
  `<img src="test"</img>`\
  (ceci ne déclenche pas d’exécution de script puisque aucun attribut événement n’est présent)

<figure><img src="../../.gitbook/assets/{50C1DB2A-BBDD-44E0-928A-257F04334961}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{24AED474-87F4-494A-AF22-B2D9ACC0341F}.png" alt=""><figcaption></figcaption></figure>

Forcer une erreur de chargement pour déclencher un handler `onerror` :\
`<img src=0 onerror=alert("xss")>`\
(ce payload utilise l’attribut événementiel `onerror` pour exécuter `alert` quand le chargement de l’image échoue)

```javascript
<img src=0 onerror=alert("xss")>
```

<figure><img src="../../.gitbook/assets/{3A8EB142-F97F-4D96-9104-AFF814B2380C}.png" alt=""><figcaption></figcaption></figure>

Le script affecte directement `innerHTML` avec la valeur `search` de l’URL ; par conséquent, des fragments HTML contenant des gestionnaires d’événements (par ex. `onerror`) ou des balises exécutables peuvent conduire à l’exécution de code. Le payload `<img src=0 onerror=alert("xss")>` provoque une erreur de chargement et exécute `alert("xss")`, démontrant la vulnérabilité DOM XSS.
