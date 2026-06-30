---
icon: microsoft
---

# Fondamentaux

{% hint style="info" %}
Active Directory stocke des informations sur les ressources d’un réseau et facilite leur organisation, leur recherche et leur gestion par les utilisateurs et les administrateurs.

Il utilise un magasin de données structuré comme base pour une organisation hiérarchique de l’information. Ce magasin est appelé **annuaire (directory)**.
{% endhint %}

Les ressources stockées dans Active Directory incluent généralement :

* Serveurs
* Imprimantes
* Comptes utilisateurs
* Équipements réseau

En plus d’un stockage d’informations (base de données), Active Directory est composé d’un ensemble de services.

#### Active Directory Domain Services (AD DS)

AD DS correspond à un ensemble de services qui contrôlent différentes opérations dans un environnement informatique (IT) :

* **Authentification** : garantit que chaque entité est bien celle qu’elle prétend être
* **Autorisation** : garantit que chaque entité a accès uniquement aux données et services qui lui sont permis
* **Résolution de noms** : permet la communication entre les éléments du réseau via des noms
* **Gestion centralisée** : permet l’application de stratégies de groupe (Group Policy)

### Structure d’Active Directory

Les principaux éléments de la structure logique d’Active Directory sont :

* **Forêts (Forests)**
* **Domaines (Domains)**
* **Unités organisationnelles (Organizational Units - OU)**

#### Forêt

Une forêt est le niveau organisationnel le plus élevé dans Active Directory.\
Chaque forêt partage un annuaire unique et représente une limite de sécurité.

#### Domaines

Les forêts peuvent contenir un ou plusieurs domaines.

#### Unités organisationnelles (OU)

Les domaines peuvent contenir une ou plusieurs unités organisationnelles.

### Stockage des données

Les informations des domaines et des unités organisationnelles sont stockées sur un **contrôleur de domaine** spécifique.

Ce stockage est appelé **Data Store**.

Les informations sont stockées sous forme d’**objets**.\
Tous les objets sont définis par un **schéma**, et l’annuaire vérifie la validité des données en se basant sur ce schéma.

### Qu’est-ce qu’un domaine ?

Un domaine est une **partition logique d’objets** au sein d’une forêt qui partagent des configurations communes en matière d’administration, de sécurité et de réplication.

Concrètement, un domaine :

* Garantit l’identité d’un utilisateur sur l’ensemble du réseau
* Fournit des services d’authentification
* Fournit des services d’autorisation
* Permet la réplication des informations entre différents contrôleurs de domaine et leur gestion comme une seule unité
* Permet la création de relations de confiance entre domaines

### Qu’est-ce qu’une unité organisationnelle (OU) ?

Une unité organisationnelle (OU) est un **objet conteneur** qui permet d’organiser d’autres objets à l’intérieur d’un domaine.

Elle a trois fonctions principales :

* Permet une visualisation organisée des objets du domaine
* Regroupe des objets auxquels on peut appliquer des stratégies de groupe (Group Policy)
* Permet de regrouper des objets afin de déléguer des droits de gestion à d’autres utilisateurs ou groupes du domaine

### Schéma Active Directory (AD Schema)

Tout ce qui est stocké dans Active Directory est représenté sous forme d’**objets**.\
Le **schéma** définit les attributs de chaque type d’objet.

Caractéristiques principales :

* Un seul schéma est défini par forêt
* Une copie du schéma est présente sur tous les contrôleurs de domaine de la forêt, garantissant une définition cohérente des objets
* Le **Data Store** utilise le schéma pour assurer l’intégrité des données

Résultat :

Tous les objets sont créés de manière uniforme, indépendamment du contrôleur de domaine qui les crée ou les modifie.

### Active Directory Data Store

Le **Data Store**, généralement appelé **annuaire (directory)**, stocke toutes les informations concernant les objets de la forêt :

* Utilisateurs
* Groupes
* Ordinateurs
* Domaines
* Unités organisationnelles (OU)

L’annuaire est stocké sur les **contrôleurs de domaine** et peut être consulté par des applications et des services réseau.

S’il existe plusieurs contrôleurs de domaine, chacun possède une **copie complète de l’annuaire** contenant toutes les informations du domaine.

***

### Composants du Data Store

#### Interfaces

Les interfaces telles que **LDAP**, **REPL**, **PAMI** et **SAM** fournissent des moyens de communication avec la base de données.

#### DSA (Directory System Agent)

Le **DSA** permet :

* D’accéder à l’annuaire
* De maintenir le schéma
* De garantir l’identité des objets
* D’imposer les types de données des attributs

#### Database Layer

La **couche base de données** est une API qui sert d’interface entre les applications et l’annuaire.

Elle empêche les applications d’interagir directement avec la base de données et gère l’accès aux enregistrements individuels du répertoire.

#### Fichiers de base de données

Les informations de l’annuaire sont stockées dans un **fichier unique de base de données**.

En complément, des **fichiers journaux (logs)** sont utilisés pour :

* Gérer les transactions
* Assurer la récupération en cas de transaction incomplète ou défaillante
