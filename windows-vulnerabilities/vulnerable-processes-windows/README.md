---
description: >-
  Abus de processus, services ou applications Windows exposant une élévation ou
  des identifiants.
hidden: true
icon: gears
---

# Processus et services vulnérables Windows

{% hint style="info" %}
Les processus et services Windows peuvent exposer des secrets, des configurations faibles ou des vulnérabilités connues. L'objectif est d'identifier le service, sa version, son contexte d'exécution et le chemin d'exploitation adapté.
{% endhint %}

```powershell
tasklist /svc
```

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-desktop" style="color:$primary;">:desktop:</i></h3></td><td><h4>TeamViewer</h4></td><td>Extraction d'un mot de passe stocké dans le registre.</td><td><a href="teamviewer-vulnerable-processes-windows-privilege-escalation.md">teamviewer-vulnerable-processes-windows-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-print" style="color:$primary;">:print:</i></h3></td><td><h4>Spooler d'impression</h4></td><td>Exploitation PrintNightmare en environnement de lab.</td><td><a href="spoolsv-vulnerable-processes-windows-privilege-escalation.md">spoolsv-vulnerable-processes-windows-privilege-escalation.md</a></td></tr></tbody></table>
