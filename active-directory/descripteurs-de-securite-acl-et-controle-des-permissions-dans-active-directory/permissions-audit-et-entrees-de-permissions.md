---
icon: shield-halved
---

# Permissions, audit et entrées de permissions

Dans les paramètres de sécurité avancés d’un objet Active Directory, on retrouve généralement plusieurs parties importantes.

#### Permissions

L’onglet **Permissions** affiche les utilisateurs ou groupes qui possèdent des droits sur l’objet.

Exemples de permissions possibles :

* lire l’objet ;
* modifier certains attributs ;
* changer le propriétaire ;
* modifier les permissions ;
* ajouter des membres à un groupe ;
* supprimer l’objet.

<figure><img src="../../.gitbook/assets/image (3244).png" alt=""><figcaption></figcaption></figure>

#### Audit

L’onglet **Audit** permet de définir quels accès doivent être journalisés.

Il sert à garder une trace lorsqu’un utilisateur effectue certaines actions sur l’objet.

Exemples :

* tentative de lecture ;
* modification ;
* changement de permissions ;
* suppression ;
* accès refusé.

<figure><img src="../../.gitbook/assets/image (3245).png" alt=""><figcaption></figcaption></figure>

#### Entrées de permissions

Les **entrées de permissions** correspondent aux lignes détaillées présentes dans une ACL.

Chaque entrée est appelée une **ACE**, ou **Access Control Entry**.

Une ACE indique :

* l’utilisateur ou le groupe concerné ;
* le type d’accès ;
* les droits accordés ;
* l’objet concerné ;
* si la permission est héritée ou non.
