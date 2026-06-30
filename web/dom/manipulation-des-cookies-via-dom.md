---
icon: code-branch
---

# Manipulation des cookies via DOM

### DOM-based cookie manipulation

{% embed url="https://portswigger.net/web-security/dom-based/cookie-manipulation/lab-dom-cookie-manipulation" %}

Ce laboratoire montre une manipulation côté client (DOM) des cookies permettant d’injecter une valeur dans la cookie `lastViewedProduct`. En modifiant cette valeur on peut provoquer une exécution de contenu (XSS) sur une autre page et appeler la fonction `print()`. L’exploitation se fait en dirigeant la victime via l’exploit server vers les pages nécessaires.

* Il existe une cookie de session nommée `lastViewedProduct` qui contient le lien du dernier produit consulté.

<figure><img src="../../.gitbook/assets/{472575CE-A517-4CD9-8FBF-39B54F2C26C8}.png" alt=""><figcaption></figcaption></figure>

* Sur la page il y a une section « Last viewed product » affichant un lien `<a href=".../product?productId=1">Last viewed product</a>`.

<figure><img src="../../.gitbook/assets/{AB74DE1F-9DE5-4422-8703-CF2DE098F4C0}.png" alt=""><figcaption></figcaption></figure>

* En altérant la valeur stockée comme « dernière page vue », le lien affiché peut être interprété comme HTML/JS.
  * En remplaçant la valeur de la cookie par une URL externe (`https://jord4n.pro`) le lien redirige vers ce site.

<figure><img src="../../.gitbook/assets/{4B4BBFEA-AF87-4629-B241-2623CF31F710}.png" alt=""><figcaption></figcaption></figure>

L’insertion de `javascript:print()` dans la valeur est interprétée par le navigateur dans ce contexte.

<figure><img src="../../.gitbook/assets/{BEE27B3D-6CE4-443D-A42D-9C8045F1087B}.png" alt=""><figcaption></figcaption></figure>

* En injectant une charge utile contenant du HTML, par exemple `productId=1&'><h1>TEST</h1>`, le contenu est rendu.

{% code overflow="wrap" %}
```html
<a href="https://0a73004204b35bb980b9218200c90043.web-security-academy.net/product?productId=1">Last viewed product</a>
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{300C232B-B69B-413A-9A59-184840499D71}.png" alt=""><figcaption></figcaption></figure>

Une charge utile scriptive comme `productId=1&'><script>print()</script>` est également interprétée et déclenche `print()`.

```
productId=1&'><script>print()</script>
```

<figure><img src="../../.gitbook/assets/{9AFEBFB1-F361-4A70-80D1-1A4716ABB890}.png" alt=""><figcaption></figcaption></figure>

1. Faire stocker à la victime dans sa cookie `lastViewedProduct` une valeur contenant l’injection (la page produit est utilisée pour enregistrer cette valeur).
2. Ensuite diriger la victime vers la page d’accueil (ou la page qui affiche « Last viewed product ») pour que la valeur mal formée soit rendue et exécute le script (`print()`).
3. Utiliser l’exploit server pour orchestrer la redirection vers la page produit (qui écrit la cookie) puis vers la page où la cookie est affichée.

{% code overflow="wrap" %}
```javascript
<iframe src="https://0a73004204b35bb980b9218200c90043.web-security-academy.net/product?productId=1&'><script>print()</script>" onload="if(!window.x){this.src='https://0a73004204b35bb980b9218200c90043.web-security-academy.net/'; window.x=1;}"></iframe>
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{9257C3B5-3544-4697-9B4B-C2DBA4B0441E}.png" alt=""><figcaption></figcaption></figure>
