---
icon: python
---

# Détournement de bibliothèques Python (hashlib) - Élévation de privilèges Linux

En tant que **utilisateur jordan**, nous voyons quels sont les privilèges Sudoers, nous essayons d'exécuter le **script Python** en tant que jordanmacia et cela fonctionne correctement :

<figure><img src="../../.gitbook/assets/Pasted image 20231123232109.png" alt=""><figcaption></figcaption></figure>

Dans ce cas, nous avons des **autorisations de lecture mais pas d'écriture**. Nous observons qu'il importe la **variable hashlib**. Si nous faisons un **locate** avec le nom de la variable, nous verrons où elle est **stockée**. Enfin, nous observons que dans le **PATH de Python**, la première est vide et cela est une vulnérabilité :

<figure><img src="../../.gitbook/assets/Pasted image 20231123233030.png" alt=""><figcaption></figcaption></figure>

Dans le même répertoire /tmp, nous créons le fichier **hashlib.py** avec le contenu suivant. Ce script, lorsque nous exécutons le script **example.py** en général, Python commence à rechercher ces bibliothèques dans le répertoire de travail actuel, puis dans les chemins définis dans la **variable sys.path**.

```python
import os 
os.system("bash)
```

Enfin, en exécutant le **example.py**, il nous donnera un accès à Bash en tant qu'utilisateur jordanmacia (nous aurons **migré vers un utilisateur** avec probablement plus de privilèges) :

<figure><img src="../../.gitbook/assets/Pasted image 20231123233815.png" alt="" width="563"><figcaption></figcaption></figure>
