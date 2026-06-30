---
icon: folder-tree
---

# Force brute - sucrack (su)

Nous allons lancer une attaque contre **su** :

```bash
sucrack -w 20 -u root passwords
```

<figure><img src="../../.gitbook/assets/{13E1E46B-97BA-494D-A41B-77447BA3BFCB}.png" alt=""><figcaption></figcaption></figure>

Il nous indique que le mot de passe est bien : **PleaseSubscribe!21**

Nous réussissons à nous connecter en tant que **root**.

<figure><img src="../../.gitbook/assets/image (743).png" alt="" width="563"><figcaption></figcaption></figure>
