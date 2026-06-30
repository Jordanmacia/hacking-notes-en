---
icon: key
---

# Énumération d’utilisateurs par temps de réponse

### Username enumeration via response timing

{% embed url="https://portswigger.net/web-security/authentication/password-based/lab-username-enumeration-via-response-timing" %}

Ce laboratoire est vulnérable à l’énumération de noms d’utilisateur en se basant sur le temps de réponse. Pour le résoudre, il faut identifier un nom d’utilisateur valide, effectuer une attaque par force brute sur son mot de passe, puis accéder à sa page de compte.

```bash
Your credentials: wiener:peter 
```

{% embed url="https://portswigger.net/web-security/authentication/auth-lab-usernames" %}

{% embed url="https://portswigger.net/web-security/authentication/auth-lab-passwords" %}

### **Analyse initiale**

Lorsque l’on teste un grand nombre de mots de passe, l’application affiche un message d’erreur indiquant qu’un nombre excessif de tentatives a été détecté.

<figure><img src="../../.gitbook/assets/{94C85D5E-85D5-4FD4-A779-8BCC8351A49E}.png" alt="" width="477"><figcaption></figcaption></figure>

Pour contourner cette protection, on ajoute l’en-tête suivant :

```bash
X-Forwarded-For: 127.0.0.2
```

### **Mesure du temps de réponse**

On envoie une requête avec une **contraseña extrêmement longue** pour l’utilisateur _wiener_ :

{% code overflow="wrap" %}
```bash
username=wiener&password=AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
```
{% endcode %}

On observe alors que la réponse met environ **3 secondes** à arriver.

En revanche, si l’on envoie la même requête avec un **nom d’utilisateur invalide**, la réponse est **quasi instantanée** :

```bash
username=dwdwd&password=AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
```

Cette différence permet donc de distinguer un **username valide** d’un invalide.

#### **Énumération avec Intruder**

Dans Intruder, on utilise la technique **Pitchfork**.

* Première position : liste de **noms d’utilisateur** à tester

<figure><img src="../../.gitbook/assets/{6B917060-177C-43FB-BC6C-A9A265F7CEFA}.png" alt=""><figcaption></figcaption></figure>

Deuxième position : liste de **différentes adresses IP** envoyées dans `X-Forwarded-For`

<figure><img src="../../.gitbook/assets/{4501EB8A-7BA4-4D12-A530-6A2BCF8616AF}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{0E72DC9F-1194-4CC3-BE7B-27566B70ACC9}.png" alt=""><figcaption></figcaption></figure>

On analyse le champ **response completed** :

les réponses associées à un utilisateur valide présentent un temps significativement plus élevé (Apache indique une valeur beaucoup plus grande).

<figure><img src="../../.gitbook/assets/{863369CA-5117-4A5C-8AE6-F62933497E92}.png" alt=""><figcaption></figcaption></figure>

Cela permet d’identifier l’utilisateur correct.

#### **Brute force du mot de passe**

Après avoir trouvé le nom d’utilisateur valide, on lance l’attaque sur son mot de passe.

<figure><img src="../../.gitbook/assets/{C272F45E-E8D1-463F-9DD9-995AB7B1B41C}.png" alt=""><figcaption></figcaption></figure>

On remarque que la tentative avec le mot de passe **chelsea** produit une réponse différente : un **302 Found**, signe que l’authentification est réussie.

<figure><img src="../../.gitbook/assets/{122670AB-B019-411C-BF83-2B4DA65EB3EF}.png" alt=""><figcaption></figcaption></figure>

L’accès au compte est alors confirmé.

<figure><img src="../../.gitbook/assets/{815C9DA3-77D7-4CCE-8B13-27F346874840}.png" alt=""><figcaption></figcaption></figure>
