---
icon: diagram-project
---

# Analyse dans BloodHound

### Rechercher un utilisateur

Dans BloodHound, on peut chercher un utilisateur, par exemple :

* user1

<figure><img src="../../.gitbook/assets/image (3233).png" alt=""><figcaption></figcaption></figure>

BloodHound affiche alors :

* ses groupes ;
* ses relations ;
* ses droits ;
* les machines liées ;
* les sessions connues ;
* les chemins d’attaque possibles.

<figure><img src="../../.gitbook/assets/image (3234).png" alt=""><figcaption></figcaption></figure>

### Voir les membres directs d’un groupe

On peut sélectionner un groupe du domaine et afficher ses **Direct Members**.

Cela permet de savoir quels utilisateurs ou groupes sont directement membres d’un groupe donné.

<figure><img src="../../.gitbook/assets/image (3235).png" alt=""><figcaption></figcaption></figure>

### Utiliser l’onglet Analysis

L’onglet **Analysis** contient des requêtes prédéfinies très utiles.

Exemples :

* trouver tous les Domain Admins ;
* trouver les chemins vers les Domain Admins ;
* trouver les utilisateurs avec droits administrateur local ;
* trouver les sessions actives ;
* trouver les chemins vers les cibles à haute valeur.

<figure><img src="../../.gitbook/assets/image (3236).png" alt="" width="467"><figcaption></figcaption></figure>

### Exemple avec un groupe `Executives`

Dans ton lab :

1. un groupe `Executives` est créé ;
2. ce groupe est associé au groupe `Administrators` ou à un groupe privilégié ;
3. l’utilisateur `user4` est ajouté au groupe `Executives`.

Dans BloodHound, on peut alors voir que :

user4 → Executives → Administrators

<figure><img src="../../.gitbook/assets/image (3237).png" alt=""><figcaption></figcaption></figure>

Cela montre un chemin de privilèges.

### Marquer un utilisateur comme High Value

Dans BloodHound, on peut marquer un utilisateur ou groupe comme **High Value Target**.

<figure><img src="../../.gitbook/assets/image (3238).png" alt=""><figcaption></figcaption></figure>

Ensuite, on peut utiliser :

`Shortest Paths to High Value Targets`

BloodHound affiche alors les chemins les plus courts permettant d’atteindre cette cible.

<figure><img src="../../.gitbook/assets/image (3239).png" alt=""><figcaption></figcaption></figure>

### Menu Help

BloodHound fournit souvent des explications dans son menu d’aide ou dans les détails des relations.

<figure><img src="../../.gitbook/assets/image (3241).png" alt=""><figcaption></figcaption></figure>

On peut y trouver :

* des explications sur le type de relation ;
* des exemples de commandes ;
* des références GitHub ;
* des références techniques ;
* parfois des liens vers NIST, blogs ou vidéos.

<figure><img src="../../.gitbook/assets/image (3240).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (3242).png" alt="" width="563"><figcaption></figcaption></figure>
