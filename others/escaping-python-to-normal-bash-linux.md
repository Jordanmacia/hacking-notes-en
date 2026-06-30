---
icon: python
---

# Sortir de Python vers Bash normal - Linux

Nous avons accédé au serveur en tant qu'utilisateur `daniel` avec un mot de passe associé à la base de données (dans cet exemple, **drupal4hawk**). Voici la commande pour se connecter :

```bash
ssh daniel@10.10.10.182
```

Mot de passe : **drupal4hawk**

Une fois connecté, nous sommes directement dans un interprète Python.

<figure><img src="../.gitbook/assets/image (865).png" alt=""><figcaption></figcaption></figure>

Pour revenir à un shell Bash normal, nous pouvons utiliser le module `os` de Python pour exécuter une commande Bash. Voici les étapes :

1.  Importer le module `os` :

    ```python
    import os
    ```
2.  Exécuter un shell Bash :

    ```python
    os.system('/bin/bash')
    ```

Cela vous permettra d'accéder à un shell Bash normal depuis l'interprète Python.

<figure><img src="../.gitbook/assets/image (866).png" alt=""><figcaption></figcaption></figure>
