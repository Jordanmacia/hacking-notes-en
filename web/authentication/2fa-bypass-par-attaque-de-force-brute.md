---
icon: key
---

# 2FA bypass par attaque de force brute

### 2FA bypass using a brute-force attack

{% embed url="https://portswigger.net/web-security/authentication/multi-factor/lab-2fa-bypass-using-a-brute-force-attack" %}

Ce laboratoire présente une authentification à deux facteurs vulnérable à une attaque par force brute.\
Les identifiants de l’utilisateur sont déjà connus, mais le code de vérification 2FA n’est pas accessible.\
L’objectif est de forcer le code MFA afin d’accéder au compte de **Carlos**.

* **Victime** : `carlos`
* **Mot de passe** : `montoya`

<figure><img src="../../.gitbook/assets/{4DED2AEE-EA63-4072-9E04-BAF3CFC206DC}.png" alt=""><figcaption></figcaption></figure>

**Contexte de l’authentification 2FA**

Après une connexion réussie avec le nom d’utilisateur et le mot de passe, l’application demande un code MFA.

La requête envoyée côté serveur ressemble à ceci :

```bash
csrf=pqkmb1Cny2T3wbbgKEdqZPweWFpyCv0A&mfa-code=1234
```

**Problème rencontré**

* Lorsqu’on teste plusieurs codes MFA, le serveur indique que le **token CSRF n’est plus valide**.

<figure><img src="../../.gitbook/assets/{C01D1654-0FBB-418B-9281-E7AE950854A1}.png" alt="" width="464"><figcaption></figcaption></figure>

* L’application redirige alors automatiquement vers la page de login.

À chaque nouvel accès à la page de connexion, un **nouveau token CSRF** est généré.

Cela empêche une attaque de force brute directe sur le paramètre `mfa-code`.

<figure><img src="../../.gitbook/assets/{AA71B106-2316-4CD6-ADDA-6F8FA67512DD}.png" alt=""><figcaption></figcaption></figure>

**Mise en place de la solution (Burp Suite)**

Pour contourner cette protection, une **macro** est utilisée afin de régénérer automatiquement un token CSRF valide à chaque tentative.

<figure><img src="../../.gitbook/assets/{CC2731F5-E07D-487D-8B38-81D8336FEA6B}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{3EF5EB33-F316-4FF5-AFDA-E9FEFFC38E36}.png" alt="" width="461"><figcaption></figcaption></figure>

**Étapes :**

1. Créer une nouvelle **macro** dans Burp Suite.

<figure><img src="../../.gitbook/assets/{595C3E70-CED1-4912-A6E8-C88D680E9903}.png" alt="" width="459"><figcaption></figcaption></figure>

* Inclure les requêtes suivantes dans la macro :
  * `GET /login`
  * `POST /login`
  * `GET /login2`

<figure><img src="../../.gitbook/assets/{3863FEBE-6FF4-468F-B4D3-A7747BA24BD0}.png" alt=""><figcaption></figcaption></figure>

1. Vérifier que la macro permet bien d’extraire un **nouveau token CSRF** à chaque exécution.

<figure><img src="../../.gitbook/assets/{C488BB59-A9A6-4DFB-B938-5A3750FFBD80}.png" alt=""><figcaption></figcaption></figure>

La macro est maintenant prête et fonctionnelle.

**Attaque par force brute du code MFA**

1. Intercepter la requête `POST` contenant le paramètre `mfa-code`.

<figure><img src="../../.gitbook/assets/{E49939DA-088C-4E64-96CC-34CD2A46A4F4}.png" alt=""><figcaption></figcaption></figure>

* Envoyer cette requête à **Intruder**.
* Définir le payload sur le champ `mfa-code`.
* Configurer une plage de valeurs de **0000 à 9999**, avec un format à **4 chiffres obligatoires**.

<figure><img src="../../.gitbook/assets/{C0CE4BB8-36E4-47F9-BC97-82B1FFB7FB68}.png" alt="" width="394"><figcaption></figcaption></figure>

Associer la macro pour que le **CSRF soit mis à jour automatiquement** à chaque requête.

<figure><img src="../../.gitbook/assets/{C167ABD2-994F-4D27-B3BE-B95DFB48A301}.png" alt=""><figcaption></figcaption></figure>

**Résultat**

* Le token CSRF change correctement à chaque tentative.
* Lorsqu’un code MFA valide est testé, la réponse du serveur diffère.
* Le code correct est identifiable par une réponse **`302 Found`**, indiquant une redirection réussie vers le compte utilisateur.

<figure><img src="../../.gitbook/assets/{D4634311-3A29-461E-9A0E-79F7D5407B5F}.png" alt=""><figcaption></figcaption></figure>
