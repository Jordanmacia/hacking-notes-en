---
icon: face-woozy
---

# Empoisonnement du cache via une requête GET anormale

### Web cache poisoning via a fat GET request

{% embed url="https://portswigger.net/web-security/web-cache-poisoning/exploiting-implementation-flaws/lab-web-cache-poisoning-fat-get" %}

Ce laboratoire est vulnérable à l’empoisonnement du cache web car il accepte des requêtes **GET avec un corps (body)**, mais **le corps n’est pas inclus dans la clé de cache**.\
Un utilisateur visite régulièrement la page d’accueil du site avec Chrome.\
L’objectif est d’empoisonner le cache afin que la réponse exécute `alert(1)` dans le navigateur de la victime.

**Analyse initiale**

En interceptant la requête vers la page d’accueil, on observe la présence du cookie suivant

<pre class="language-http"><code class="lang-http"><strong>Cookie: country=[object Object]
</strong></code></pre>

Ce cookie est généré à partir du fichier JavaScript chargé par la page :

```bash
/js/geolocate.js
```

<figure><img src="../../.gitbook/assets/{37A0209B-9D6E-4FEF-BB1E-9D33093BCC00}.png" alt=""><figcaption></figcaption></figure>

**Analyse du fichier `geolocate.js`**

En accédant directement à :\
`/js/geolocate.js?callback=setCountryCookie`

On obtient le code suivant :

{% code overflow="wrap" %}
```javascript
const setCountryCookie = (country) => { 
    document.cookie = 'country=' + country;
};
const setLangCookie = (lang) => { 
    document.cookie = 'lang=' + lang; 
};
setCountryCookie"({"country":"United Kingdom"});
```
{% endcode %}

On constate que :

* Le paramètre `callback` est utilisé pour définir la fonction appelée.
* La valeur passée est ensuite exécutée côté client.

**Exploitation de la vulnérabilité**

Lors du chargement de la page d’accueil, le site appelle automatiquement :\
`/js/geolocate.js?callback=setCountryCookie`

En exploitant le fait que :

* Le serveur accepte les requêtes GET avec un body.
* Le body n’est pas pris en compte dans la clé de cache.

```bash
callback=alert(1)
```

<figure><img src="../../.gitbook/assets/{772A3B06-9123-4953-BACB-06F8D08DABA6}.png" alt=""><figcaption></figcaption></figure>

On force un **nouveau paramètre `callback`** dans le corps de la requête GET, en lui donnant la valeur suivante :

<figure><img src="../../.gitbook/assets/{E92EC295-36D2-427D-8221-3BCC26B2A8BF}.png" alt=""><figcaption></figcaption></figure>

La réponse mise en cache contient désormais l’appel à `alert(1)`.

<figure><img src="../../.gitbook/assets/{234018E6-2202-4AE5-8C2D-E76CAC9D34C2}.png" alt=""><figcaption></figcaption></figure>
