---
description: >-
  Active Directory security notes for Analysis in BloodHound, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
icon: magnifying-glass
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
---

# Analysis in BloodHound

### Search for a user

In BloodHound, you can search for a user, for example:

* user1

<figure><img src="../../.gitbook/assets/image (3233).png" alt=""><figcaption></figcaption></figure>

BloodHound affiche alors :

* its groups;
* ses relations ;
* their rights;
* linked machines;
* les sessions connues ;
* les chemins d’attaque possibles.

<figure><img src="../../.gitbook/assets/image (3234).png" alt=""><figcaption></figcaption></figure>

### View direct members of a group

You can select a domain group and display its **Direct Members**.

This allows you to know which users or groups are direct members of a given group.

<figure><img src="../../.gitbook/assets/image (3235).png" alt=""><figcaption></figcaption></figure>

### Use the Analysis tab

The **Analysis** tab contains very useful predefined queries.

Exemples :

* trouver tous les Domain Admins ;
* find paths to Domain Admins;
* find users with local administrator rights;
* trouver les sessions actives ;
* find paths to high-value targets.

<figure><img src="../../.gitbook/assets/image (3236).png" alt="" width="467"><figcaption></figcaption></figure>

### Example with a group `Executives`

In your lab:

1. a `Executives` group is created;
2. this group is associated with the `Administrators` group or a privileged group;
3. user `user4` is added to the `Executives` group.

In BloodHound, we can then see that:

user4 → Executives → Administrators

<figure><img src="../../.gitbook/assets/image (3237).png" alt=""><figcaption></figcaption></figure>

This shows a privilege path.

### Mark a user as High Value

In BloodHound, you can mark a user or group as **High Value Target**.

<figure><img src="../../.gitbook/assets/image (3238).png" alt=""><figcaption></figcaption></figure>

Then, we can use:

`Shortest Paths to High Value Targets`

BloodHound then displays the shortest paths to reach this target.

<figure><img src="../../.gitbook/assets/image (3239).png" alt=""><figcaption></figcaption></figure>

### Menu Help

BloodHound often provides explanations in its help menu or in relationship details.

<figure><img src="../../.gitbook/assets/image (3241).png" alt=""><figcaption></figcaption></figure>

You can find there:

* explanations about the relationship type;
* des exemples de commandes ;
* GitHub references;
* technical references;
* sometimes links to NIST, blogs or videos.

<figure><img src="../../.gitbook/assets/image (3240).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (3242).png" alt="" width="563"><figcaption></figcaption></figure>
