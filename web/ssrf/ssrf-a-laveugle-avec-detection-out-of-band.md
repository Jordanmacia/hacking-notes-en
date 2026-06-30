---
icon: server
---

# SSRF à l’aveugle avec détection out-of-band

### Blind SSRF with out-of-band detection

{% embed url="https://portswigger.net/web-security/ssrf/blind/lab-out-of-band-detection" %}

Ce laboratoire utilise un module d’analyse qui effectue une requête HTTP vers l’URL présente dans l’en-tête **Referer** lorsqu’une page produit est chargée.\
Pour résoudre le lab, il faut exploiter ce comportement afin de déclencher une requête vers le serveur public **Burp Collaborator**.

<figure><img src="../../.gitbook/assets/image (344).png" alt=""><figcaption></figcaption></figure>

On constate que la page récupère la valeur du header _Referer_.\
L’objectif est donc de rediriger cette requête vers notre instance Collaborator.

Il suffit d’envoyer une requête contenant un _Referer_ malveillant, par exemple :

```
Referer: https://ld2xyh6ornbpdovp5ww0sartzk5bt1hq.oastify.com
```

Le serveur effectue alors une requête sortante, qui apparaît dans Burp Collaborator, confirmant l’exploitation SSRF à l’aveugle.

<figure><img src="../../.gitbook/assets/image (345).png" alt=""><figcaption></figcaption></figure>
