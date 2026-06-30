---
icon: user-lock
---

# Filtrage de données lors d’une redirection avec ID contrôlé par paramètre

### User ID controlled by request parameter with data leakage in redirect

{% embed url="https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter-with-data-leakage-in-redirect" %}

Ce lab présente une vulnérabilité de contrôle d’accès dans laquelle des informations sensibles sont divulguées dans le corps d’une réponse de redirection.\
L’objectif est d’obtenir la clé API de l’utilisateur _carlos_ et de la soumettre en solution.\
Identifiants fournis : **wiener:peter**

#### **Analyse et exploitation**

Lorsque nous tentons d’accéder au compte de _carlos_ via :

```bash
/my-account?id=carlos
```

<figure><img src="../../.gitbook/assets/image (275).png" alt="" width="563"><figcaption></figcaption></figure>

l’application nous redirige automatiquement vers la page de connexion.

Pour exploiter cela, il faut **intercepter la réponse de redirection**, ce qui implique de modifier la configuration du proxy afin de capturer les réponses **même sans en-tête Content-Type**.

<figure><img src="../../.gitbook/assets/image (273).png" alt=""><figcaption></figcaption></figure>

En interceptant la réponse de :

```bash
/my-account?id=carlos
```

<figure><img src="../../.gitbook/assets/image (274).png" alt=""><figcaption></figcaption></figure>

Une autre approche aurait consisté à configurer une règle dans le proxy pour **remplacer le code 302 Found par un 200 OK**, ce qui permettrait d’afficher directement le contenu divulgué.

<figure><img src="../../.gitbook/assets/image (276).png" alt="" width="563"><figcaption></figcaption></figure>
