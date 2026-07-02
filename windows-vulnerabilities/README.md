---
description: >-
  Notes d'élévation de privilèges, d'extraction d'credentials et d'analyse
  locale sur Windows.
hidden: true
noIndex: true
noRobotsIndex: true
icon: windows
---

# Windows Security

{% hint style="info" %}
Cette section regroupe les notes utiles pour l'énumération et l'exploitation locale de systèmes Windows: privilèges utilisateur, UAC, services vulnérables, extraction d'credentials, noyau et analyse de binaires. Les techniques Active Directory sont centralisées dans la section dédiée.
{% endhint %}

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-windows" style="color:$primary;">:windows:</i></h3></td><td><h4>Élévation locale et credentials</h4></td><td>UAC, AlwaysInstallElevated, Mimikatz et secrets Windows locaux.</td><td><a href="windows-vulnerabilities-1/">windows-vulnerabilities-1</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$primary;">:user-lock:</i></h3></td><td><h4>Privilèges Windows</h4></td><td>Abus de privilèges visibles avec whoami /priv.</td><td><a href="whoami-priv-windows-exploitation/">whoami-priv-windows-exploitation</a></td></tr><tr><td><h3><i class="fa-users-gear" style="color:$primary;">:users-gear:</i></h3></td><td><h4>Groupes et niveaux d'intégrité</h4></td><td>Interprétation de whoami /groups et des niveaux d'intégrité.</td><td><a href="whoami-groups-windows-exploitation/">whoami-groups-windows-exploitation</a></td></tr><tr><td><h3><i class="fa-gears" style="color:$primary;">:gears:</i></h3></td><td><h4>Processus et services vulnérables</h4></td><td>Abus de services Windows ou d'applications exposant des secrets.</td><td><a href="vulnerable-processes-windows/">vulnerable-processes-windows</a></td></tr><tr><td><h3><i class="fa-microchip" style="color:$primary;">:microchip:</i></h3></td><td><h4>Exploitation du noyau</h4></td><td>Cas d'exploitation kernel Windows selon version et correctifs.</td><td><a href="kernel-exploitation-windows/">kernel-exploitation-windows</a></td></tr><tr><td><h3><i class="fa-file-code" style="color:$primary;">:file-code:</i></h3></td><td><h4>Analyse binaire</h4></td><td>Analyse d'exécutables Windows et extraction d'informations utiles.</td><td><a href="binary-analysis-windows/">binary-analysis-windows</a></td></tr><tr><td><h3><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h3></td><td><h4>Relais SMB</h4></td><td>Note réseau Windows sur la capture et le relais NTLM en lab.</td><td><a href="relais-smb-environnement-windows.md">relais-smb-environnement-windows.md</a></td></tr></tbody></table>
