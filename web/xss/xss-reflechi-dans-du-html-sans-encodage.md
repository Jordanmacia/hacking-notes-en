---
icon: code
---

# XSS réfléchi dans du HTML sans encodage

### Reflected XSS into HTML context with nothing encoded

{% embed url="https://portswigger.net/web-security/cross-site-scripting/reflected/lab-html-context-nothing-encoded" %}

Le laboratoire présente une vulnérabilité XSS réfléchie basique dans la fonction de recherche. La chaîne renvoyée par l’application s’insère dans le contexte HTML sans aucune transformation.

<figure><img src="../../.gitbook/assets/{8806A36C-D64A-499F-BA3D-B13ADA10D4EA}.png" alt=""><figcaption></figcaption></figure>

#### Exemple de payload

Exploiter la vulnérabilité par une attaque XSS réfléchie qui exécute la fonction `alert`.

```javascript
<script>alert("xss")</script>
```

<figure><img src="../../.gitbook/assets/{1AE0AB9D-873F-4724-895A-EF8F10A8CC78}.png" alt=""><figcaption></figcaption></figure>
