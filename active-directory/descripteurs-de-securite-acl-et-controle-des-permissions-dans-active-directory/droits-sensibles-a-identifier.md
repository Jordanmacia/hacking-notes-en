---
icon: shield-halved
---

# Droits sensibles à identifier

Lors de l’analyse des ACL, certains droits sont particulièrement importants.

| Droit               | Impact potentiel                               |
| ------------------- | ---------------------------------------------- |
| `GenericAll`        | Contrôle total sur l’objet                     |
| `GenericWrite`      | Modification de plusieurs attributs de l’objet |
| `WriteOwner`        | Possibilité de changer le propriétaire         |
| `WriteDacl`         | Possibilité de modifier les permissions        |
| `WriteMembers`      | Possibilité d’ajouter des membres à un groupe  |
| `AllExtendedRights` | Accès à plusieurs droits étendus sensibles     |

Ces droits peuvent créer des chemins de privilèges dans Active Directory.
