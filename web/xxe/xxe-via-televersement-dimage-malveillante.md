---
icon: file-code
---

# XXE via téléversement d'image malveillante

### Exploiting XXE via image file upload

{% embed url="https://portswigger.net/web-security/xxe/lab-xxe-via-file-upload" %}

Exploiter une vulnérabilité XXE en envoyant une image (SVG) malveillante qui, lors du traitement par la bibliothèque Apache Batik, révèle le contenu d’un fichier local. L’exercice demande d’uploader un avatar SVG affichant le contenu de `/etc/hostname` puis de soumettre ce nom d’hôte comme solution.

Le site propose un formulaire d’ajout d’avatar pour les commentaires. En interceptant la requête d’upload, on constate que le fichier envoyé est ensuite analysé côté serveur par Apache Batik (traitement XML).

<figure><img src="../../.gitbook/assets/{5916D6B8-BF3F-4B83-81A1-7939B73F35DF}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{DC74CA07-F8EC-417A-8DF2-5749BFA83626}.png" alt=""><figcaption></figcaption></figure>

{% embed url="https://github.com/swisskyrepo/PayloadsAllTheThings/tree/master/XXE%20Injection" %}

Créer un fichier SVG contenant une déclaration `<!DOCTYPE>` qui définit une entité externe pointant vers `file:///etc/hostname`, puis insérer cette entité dans le texte SVG de façon à ce que, une fois rendu/traité, le contenu du fichier soit injecté dans l’image affichée.

```svg
<?xml version="1.0" standalone="yes"?>
<!DOCTYPE test [ <!ENTITY xxe SYSTEM "file:///etc/hostname" > ]>
<svg width="128px" height="128px" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" version="1.1">
   <text font-size="16" x="0" y="16">&xxe;</text>
</svg>
```

<figure><img src="../../.gitbook/assets/{5AC5DB1F-C391-431C-9982-BD190FA54C67}.png" alt=""><figcaption></figcaption></figure>

Après upload, l’affichage de l’avatar dans la section des commentaires montre que le serveur a interprété le SVG et rendu la valeur de l’entité — le contenu de `/etc/hostname` apparaît dans l’image, ce qui permet de récupérer le nom d’hôte et de soumettre la solution.

<figure><img src="../../.gitbook/assets/{AC47938B-9598-40B7-851B-A27A65E30360}.png" alt=""><figcaption></figcaption></figure>
