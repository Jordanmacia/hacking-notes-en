---
icon: shield-halved
---

# Identification des ACL vulnérables

Pour commencer l’analyse, on peut filtrer les ACL d’un groupe sensible, par exemple le groupe des administrateurs du domaine.

<details>

<summary><strong>Liste des ACE vulnérables</strong></summary>

**ForceChangePassword** : donne la capacité de modifier le mot de passe de l’utilisateur cible sans connaître son mot de passe actuel. Peut être abusé avec `Set-DomainUserPassword`.

**AddMembers** : donne la capacité d’ajouter des utilisateurs, groupes ou ordinateurs arbitraires au groupe cible. Peut être abusé avec `Add-DomainGroupMember`.

**GenericAll** : donne un contrôle total sur l’objet. Cela inclut, par exemple, la possibilité d’ajouter d’autres utilisateurs à un groupe, de changer le mot de passe d’un utilisateur sans connaître son mot de passe actuel, ou d’enregistrer un SPN sur un objet utilisateur. Peut être abusé avec `Set-DomainUserPassword` ou `Add-DomainGroupMember`.

**GenericWrite** : donne la capacité de modifier n’importe quel attribut non protégé de l’objet cible. Par exemple, modifier l’attribut `scriptPath` d’un utilisateur cible afin que cet utilisateur exécute les commandes ou exécutables spécifiés lors de sa prochaine connexion. Peut être abusé avec `Set-DomainObject`.

**WriteOwner** : donne la capacité de modifier le propriétaire de l’objet cible. Une fois que le propriétaire de l’objet a été changé vers un utilisateur contrôlé par l’attaquant, celui-ci peut manipuler l’objet selon les permissions qu’il se donne ensuite. Peut être abusé avec `Set-DomainObjectOwner`.

**WriteDACL** : donne la capacité d’écrire une nouvelle ACE dans la DACL de l’objet cible. Par exemple, un attaquant peut ajouter une nouvelle ACE dans la DACL de l’objet cible afin de s’accorder le contrôle total sur cet objet. Peut être abusé avec `Add-NewADObjectAccessControlEntry`.

**AllExtendedRights** : donne la capacité d’effectuer toutes les actions associées aux droits étendus Active Directory sur l’objet cible. Par exemple, ajouter des utilisateurs à un groupe ou forcer le changement du mot de passe d’un utilisateur cible. Peut être abusé avec `Set-DomainUserPassword` ou `Add-DomainGroupMember`.

</details>

{% code overflow="wrap" %}
```powershell
Get-DomainObjectAcl -Identity "Admins. del dominio"
```
{% endcode %}

Selon la langue du système, le groupe peut aussi apparaître sous le nom :

```bash
Admins. del dominio
```

ou :

```bash
Domain Admins
```

Cette commande retourne les permissions appliquées à l’objet, mais les identités apparaissent souvent sous forme de **SID**.

<figure><img src="../../.gitbook/assets/image (3249).png" alt=""><figcaption></figcaption></figure>
