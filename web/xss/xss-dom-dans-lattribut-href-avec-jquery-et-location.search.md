---
icon: code
---

# XSS DOM dans l’attribut href avec jQuery et location.search

### DOM XSS in jQuery anchor href attribute sink using location.search source

{% embed url="https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-jquery-href-attribute-sink" %}

Vulnérabilité DOM XSS sur la page d’envoi de feedback. Le site utilise la fonction `$` de jQuery pour sélectionner un élément `<a>` (le lien « back ») et remplace son attribut `href` par une valeur extraite de `location.search`. Cette valeur est contrôlable via l’URL.

**But du labo :**\
Faire en sorte que le lien « back » déclenche `alert(document.cookie)` lorsqu’on clique dessus (exécuter une alerte contenant les cookies de la page).

<figure><img src="../../.gitbook/assets/{DEA680DF-93BC-4DBC-8C56-DE289A554F15}.png" alt=""><figcaption></figcaption></figure>

**Observations :**

* Le bouton « back » renvoie à la racine du site ; il est connecté à un paramètre `returnPath` présent dans l’URL.
* En modifiant `returnPath`, on peut définir la destination du lien `href`.

Utiliser un schéma JavaScript dans le `href` :

```javascript
javascript:alert(0)
```

Pour récupérer la cookie de session et l’afficher :

```javascript
javascript:alert(document.cookie)
```

<figure><img src="../../.gitbook/assets/{1F6159B5-826F-4C62-B7BD-553F80FC3367}.png" alt=""><figcaption></figcaption></figure>
