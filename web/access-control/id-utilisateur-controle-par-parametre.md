---
icon: user-lock
---

# ID utilisateur contrôlé par paramètre

### User ID controlled by request parameter

{% embed url="https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter" %}

Ce laboratoire présente une vulnérabilité d’**élévation horizontale de privilèges** sur la page du compte utilisateur.\
Pour résoudre le lab, il faut récupérer la **clé API de l’utilisateur&#x20;**_**carlos**_ et la soumettre comme solution.\
Vous pouvez vous connecter avec les identifiants suivants : **wiener:peter**.

<figure><img src="../../.gitbook/assets/image (266).png" alt=""><figcaption></figcaption></figure>

Dans notre propre panneau utilisateur (celui de _wiener_), nous observons que l’ID du compte est transmis dans un paramètre de l’URL.

En modifiant ce paramètre et en remplaçant notre ID par celui de _carlos_, par exemple :

```bash
/my-account?id=carlos
```

La page affiche alors les informations du compte de _carlos_, ce qui nous permet de récupérer sa **clé API**.

<figure><img src="../../.gitbook/assets/image (267).png" alt=""><figcaption></figcaption></figure>
