---
description: >-
  Techniques locales Windows liées à UAC, AlwaysInstallElevated et l'extraction
  d'identifiants.
hidden: true
icon: windows
---

# Élévation locale et identifiants Windows

{% hint style="info" %}
Ces notes couvrent des vérifications locales utiles après l'obtention d'un accès Windows: configuration UAC, installation MSI élevée, secrets en mémoire et fichiers de configuration contenant des identifiants.
{% endhint %}

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-box-open" style="color:$primary;">:box-open:</i></h3></td><td><h4>AlwaysInstallElevated</h4></td><td>Abus d'une configuration MSI dangereuse pour obtenir des privilèges élevés.</td><td><a href="alwaysinstallelevated-elevation-locale-windows.md">alwaysinstallelevated-elevation-locale-windows.md</a></td></tr><tr><td><h3><i class="fa-user-shield" style="color:$primary;">:user-shield:</i></h3></td><td><h4>Contournement UAC</h4></td><td>Vérification du niveau UAC et usage d'UACMe en lab.</td><td><a href="bypass-uac-user-account-control.md">bypass-uac-user-account-control.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Extraction de hashes avec Mimikatz</h4></td><td>Récupération de secrets LSASS, SAM et LSA dans un contexte autorisé.</td><td><a href="dumping-hashes-with-mimikatz.md">dumping-hashes-with-mimikatz.md</a></td></tr><tr><td><h3><i class="fa-file-lines" style="color:$primary;">:file-lines:</i></h3></td><td><h4>Identifiants dans les fichiers Windows</h4></td><td>Recherche d'identifiants dans les fichiers de déploiement et de configuration.</td><td><a href="windows-credential-dumping.md">windows-credential-dumping.md</a></td></tr></tbody></table>
