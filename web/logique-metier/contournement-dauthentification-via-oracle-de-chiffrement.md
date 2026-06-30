---
icon: lightbulb
---

# Contournement d’authentification via oracle de chiffrement

### Authentication bypass via encryption oracle

{% embed url="https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-authentication-bypass-via-encryption-oracle" %}

**Description du laboratoire**

Ce laboratoire présente une faille logique exposant un **oracle de chiffrement** côté serveur. En exploitant cette faiblesse, il est possible de forger une valeur chiffrée valide afin de contourner l’authentification, accéder au panneau d’administration et supprimer l’utilisateur **carlos**.

Identifiants fournis :

* Utilisateur : `wiener`
* Mot de passe : `peter`

**Observation initiale**

Sur la page de connexion, l’option **“stay logged in”** est disponible.

<figure><img src="../../.gitbook/assets/{3E36DA00-915F-4E99-A834-06AC0A639BAC}.png" alt=""><figcaption></figcaption></figure>

Lorsqu’elle est utilisée, une cookie chiffrée en **Base64** est générée et stockée côté client.

<figure><img src="../../.gitbook/assets/{45D84F5E-FC68-4377-AE0C-264F6B775F2D}.png" alt=""><figcaption></figcaption></figure>

```bash
echo '0HE6oMYJL//S1fLwttqR7WMF3EX4KJmvfFRI53qpVnk=' | base64 -d

�q:�� /�����ڑ�c�E�(��|TH�z�Vy%
```

### Mise en évidence de l’oracle de chiffrement

Lorsqu’un commentaire valide est soumis, aucune réponse particulière n’est observée.

<figure><img src="../../.gitbook/assets/{CA4664B4-97B1-454D-BAF5-98D4D7777D0E}.png" alt=""><figcaption></figcaption></figure>

En revanche, si un commentaire provoque une erreur applicative (par exemple une adresse email invalide), le serveur :

* renvoie un message d’erreur affiché à l’écran ;

{% code overflow="wrap" %}
```bash
csrf=cFMQUjAyzETtEr8TLsoir7V5p4C3m4ZG&postId=4&comment=test&name=test&email=test&website=https://localhost
```
{% endcode %}

* génère une **nouvelle cookie `notification`**, chiffrée.

Le contenu affiché est par exemple :

<figure><img src="../../.gitbook/assets/{98731CE0-7072-4F6F-820E-A8ABAAFFE738}.png" alt=""><figcaption></figcaption></figure>

Cela montre que :

* le serveur **déchiffre** le contenu de la cookie `notification` ;

<figure><img src="../../.gitbook/assets/{A516BF0D-8173-48BA-9854-D8E725E90EF8}.png" alt=""><figcaption></figcaption></figure>

Le serveur agit donc comme un **oracle de chiffrement et de déchiffrement**.

* le texte déchiffré est **réinjecté dans la réponse HTML**.

<figure><img src="../../.gitbook/assets/{6FA85698-84B5-498A-B262-9B0CAF4181DA}.png" alt=""><figcaption></figcaption></figure>

### Corrélation avec la cookie “stay logged in”

En injectant la valeur chiffrée de la cookie **“stay logged in”** dans la cookie `notification`, le serveur affiche son contenu en clair.

Le format observé est :

<figure><img src="../../.gitbook/assets/{2E30F536-1AB8-430A-9F77-F7E116B0D862}.png" alt=""><figcaption></figcaption></figure>

Cela correspond clairement à :

* un nom d’utilisateur ;
* un timestamp.

#### Forgery d’une identité administrateur

L’objectif est alors de faire chiffrer par le serveur la chaîne suivante :

```bash
administrator:1766913113564
```

<figure><img src="../../.gitbook/assets/{B99DE7CF-7BCE-4058-9E02-DF9F6A451DF9}.png" alt=""><figcaption></figcaption></figure>

Pour cela, cette valeur est injectée dans le champ vulnérable (commentaire/email invalide), ce qui provoque :

* l’affichage du message d’erreur contenant cette chaîne ;

<figure><img src="../../.gitbook/assets/{F469F5A4-6D70-41BA-9326-889C2BC22AFA}.png" alt=""><figcaption></figcaption></figure>

la génération d’une nouvelle cookie `notification` chiffrée, incluant le texte injecté.

{% code overflow="wrap" %}
```bash
Set-Cookie: notification=VQbs3ex4CbvKjTm0LM5wuZa79pnAzKI9MEsa1O0MbX%2fJpfl9baj6yL3ryxh4u6nyiWHVwxP7%2fVDPyft%2f1qAbbQ%3d%3d; HttpOnly
```
{% endcode %}

### Identification de l’algorithme de chiffrement

En tronquant arbitrairement la valeur chiffrée, le serveur retourne l’erreur suivante

```bash
PTBLGtTtDG1/yaX5fW2o%2bsi968sYeLup8olh1cMT%2b/1Qz8n7f9agG20%3d
```

`Input length must be multiple of 16 when decrypting with padded cipher`

<figure><img src="../../.gitbook/assets/{86526481-7898-40D5-8113-809AAE3C7710}.png" alt=""><figcaption></figcaption></figure>

Cela indique clairement l’utilisation de **AES avec padding**, fonctionnant par blocs de **16 octets**.

<figure><img src="../../.gitbook/assets/{A6A7EDD6-E0F9-4DDC-99CE-CA4AFBE3E432}.png" alt=""><figcaption></figcaption></figure>

#### Manipulation des blocs de chiffrement

Le problème rencontré est la présence de caractères de padding invalides en fin de message.\
Pour y remédier, la chaîne injectée est précédée de caractères de remplissage afin d’aligner correctement les blocs :

```
xxxxxxxxxadministrator:1766913113564
```

<figure><img src="../../.gitbook/assets/{3FB22BF1-1A82-41BE-966D-0E22EFD0D949}.png" alt=""><figcaption></figcaption></figure>

Une nouvelle cookie chiffrée est alors générée.

VQbs3ex4CbvKjTm0LM5wuZJqwlVboMZ2IzNuiTfVH6iHj9RZUT59d5kGoS64tVE5wWiEfmp6VbJG%2bb%2fNW5%2bblA%3d%3d

### Découpage et recomposition de la cookie

En supprimant les **deux premiers blocs chiffrés** (correspondant au remplissage), il reste uniquement les blocs contenant :

<figure><img src="../../.gitbook/assets/{B155871E-4388-4A10-BEB4-7B2665F6EF57}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{C52B4886-B120-45A9-B85C-755072EB80DD}.png" alt=""><figcaption></figcaption></figure>

Cette valeur chiffrée finale est acceptée par le serveur.

```
h4/UWVE%2bfXeZBqEuuLVROcFohH5qelWyRvm/zVufm5Q%3d
```

<figure><img src="../../.gitbook/assets/{9B975810-3156-49D5-BBE6-87F32FCBF48B}.png" alt=""><figcaption></figcaption></figure>

#### Contournement de l’authentification

Étapes finales :

1. Supprimer la cookie de session existante.
2. Remplacer la valeur de la cookie **“stay logged in”** par la valeur chiffrée forgée.
3. Rafraîchir la page.

<figure><img src="../../.gitbook/assets/{F7D93958-A273-4244-8FE3-5A0243528964}.png" alt=""><figcaption></figcaption></figure>
