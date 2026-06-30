---
icon: user-lock
---

# Fonctionnalité d’administration avec URL imprévisible

### Unprotected admin functionality with unpredictable URL

{% embed url="https://portswigger.net/web-security/access-control/lab-unprotected-admin-functionality-with-unpredictable-url" %}

Ce laboratoire contient un panneau d’administration non protégé. Celui-ci se trouve à une URL difficile à deviner, mais l’emplacement est révélé quelque part dans l’application.

Pour résoudre le lab, il faut accéder au panneau d’administration puis supprimer l’utilisateur **carlos**.

<figure><img src="../../.gitbook/assets/image (260).png" alt=""><figcaption></figcaption></figure>

En inspectant le code source de la page, on découvre la route utilisée par l’interface d’administration :

```bash
/admin-u4m901
```

<figure><img src="../../.gitbook/assets/image (261).png" alt=""><figcaption></figcaption></figure>
