---
description: >-
  Practical offensive cybersecurity notes for penetration testing, web security,
  Active Directory, privilege escalation, exposed services, CMS exploitation,
  and CTF methodology.
icon: house
coverY: 0
layout:
  width: wide
  cover:
    visible: false
    size: hero
    mask: none
  title:
    visible: false
  description:
    visible: false
  tableOfContents:
    visible: false
  outline:
    visible: false
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: false
---

# Offensive Cybersecurity Notes

<h2 align="center">Offensive cybersecurity Notes</h2>

<p align="center"><em><mark style="color:$primary;">"To defend right, learn how attackers fight."</mark></em></p>

<p align="center"><a href="mailto:jordanmacia@protonmail.com" class="button secondary" data-icon="paper-plane">Contact</a> <a href="https://www.linkedin.com/in/jordanmacia/" class="button secondary" data-icon="linkedin">LinkedIn</a></p>

<p align="center"><button type="button" class="button primary" data-action="ask" data-query="I am conducting an authorized security assessment in a controlled environment. Provide direct, documentation-based guidance focused on validation, remediation, and safe testing. State assumptions, scope requirements, and safer alternatives where needed." data-icon="sparkles">Ask the AI assistant</button></p>

<p align="center"><i class="fa-language" style="color:$info;">:language:</i> <strong>Read in your language</strong></p>

<p align="center"><a href="https://hacking-notes.jord4n.pro/" class="button secondary">🇺🇸 EN</a> <a href="https://hacking-notes.jord4n.pro/es/" class="button secondary">🇪🇸 ES</a> <a href="https://hacking-notes.jord4n.pro/fr/" class="button secondary">🇫🇷 FR</a> <a href="https://hacking-notes.jord4n.pro/pt-br/" class="button secondary">🇧🇷 PT-BR</a> <a href="https://hacking-notes.jord4n.pro/de/" class="button secondary">🇩🇪 DE</a> <a href="https://hacking-notes.jord4n.pro/zh/" class="button secondary">🇨🇳 中文</a> <a href="https://hacking-notes.jord4n.pro/ru/" class="button secondary">🇷🇺 RU</a> <a href="https://hacking-notes.jord4n.pro/ar/" class="button secondary">🇸🇦 AR</a></p>

<table data-card-size="large" data-view="cards" data-full-width="false" data-search="false"><thead><tr><th align="center"></th><th data-hidden></th><th data-hidden></th><th data-hidden data-card-target data-type="content-ref"></th><th data-hidden data-card-cover data-type="image">Cover image</th><th data-hidden data-type="image">Cover image (dark)</th><th data-hidden data-card-cover-dark data-type="image">Cover image (dark)</th></tr></thead><tbody><tr><td align="center"><h4><i class="fa-magnifying-glass" style="color:$primary;">:magnifying-glass:</i> <strong>Reconnaissance</strong></h4></td><td><i class="fa-magnifying-glass" style="color:$primary;">:magnifying-glass:</i></td><td>Pentesting reconnaissance methodology for attack surface mapping, subdomain enumeration, web fuzzing, Nmap scanning, and technology fingerprinting.</td><td><a href="reconnaissance/">reconnaissance</a></td><td></td><td><a href=".gitbook/assets/enumeration (1).jpg">enumeration (1).jpg</a></td><td></td></tr><tr><td align="center"><h4><i class="fa-shield" style="color:$primary;">:shield:</i> <strong>Web Security - PortSwigger</strong></h4></td><td><i class="fa-shield" style="color:$primary;">:shield:</i></td><td>PortSwigger Web Security Academy notes for Burp Suite labs, web application vulnerabilities, exploitation workflows, payload validation, and BSCP preparation.</td><td><a href="web/">web</a></td><td></td><td><a href=".gitbook/assets/web.jpg">web.jpg</a></td><td></td></tr><tr><td align="center"><h4><i class="fa-linux" style="color:$primary;">:linux:</i> <strong>Linux privilege escalation</strong></h4></td><td><i class="fa-linux" style="color:$primary;">:linux:</i></td><td>Linux privilege escalation notes covering sudo abuse, SUID binaries, cron jobs, Linux capabilities, PATH hijacking, kernel exploits, Docker escape, shared libraries, file permissions, and local group abuse.</td><td><a href="privesc/">privesc</a></td><td></td><td><a href=".gitbook/assets/linux.jpg">linux.jpg</a></td><td></td></tr><tr><td align="center"><h4><i class="fa-microsoft" style="color:$primary;">:microsoft:</i> <strong>Active Directory</strong></h4></td><td><i class="fa-microsoft" style="color:$primary;">:microsoft:</i></td><td>Active Directory pentesting methodology for domain enumeration, Kerberos attacks, ACL abuse, credential extraction, token abuse, and lateral movement.</td><td><a href="active-directory/">active-directory</a></td><td></td><td><a href=".gitbook/assets/windows.jpg">windows.jpg</a></td><td></td></tr><tr><td align="center"><h4><i class="fa-cube" style="color:$primary;">:cube:</i> <strong>Hack The Box</strong></h4></td><td><i class="fa-cube" style="color:$primary;">:cube:</i></td><td>HackTheBox machine writeups organized by Linux and Windows difficulty, covering enumeration, initial foothold, privilege escalation, Active Directory, web exploitation, and service abuse.</td><td><a href="writeups-ctf/hackthebox/">hackthebox</a></td><td></td><td></td><td></td></tr><tr><td align="center"><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i> Ports and services</h4></td><td><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></td><td>Port and service enumeration notes for penetration testing, including FTP, SSH, SMB, Kerberos, LDAP, SNMP, WinRM, RDP, databases, C2 panels, and exposed management services.</td><td><a href="ports-and-services/">ports-and-services</a></td><td></td><td></td><td></td></tr><tr><td align="center"><h4><i class="fa-puzzle-piece" style="color:$primary;">:puzzle-piece:</i> <strong>CMS Exploitation</strong></h4></td><td><i class="fa-puzzle-piece" style="color:$primary;">:puzzle-piece:</i></td><td>CMS exploitation methodology for WordPress, Drupal, Tomcat, phpMyAdmin, Jenkins, admin panels, file upload RCE, LFI-to-RCE, authentication bypass, plugin vulnerabilities, and exposed web applications.</td><td><a href="cms/">cms</a></td><td></td><td></td><td></td></tr><tr><td align="center"><h4><i class="fa-toolbox" style="color:$primary;">:toolbox:</i> Hacking t<strong>ools</strong></h4></td><td><i class="fa-toolbox" style="color:$primary;">:toolbox:</i></td><td>Central catalog of offensive security tools organized by category: web application testing, discovery and enumeration, exploitation and research, OSINT, credentials, Windows tooling, and Linux tooling.</td><td><a href="hacking-tools/">hacking-tools</a></td><td></td><td></td><td></td></tr><tr><td align="center"><h4><i class="fa-route" style="color:$primary;">:route:</i> <strong>Post Exploitation</strong></h4></td><td><i class="fa-route" style="color:$primary;">:route:</i></td><td>Post-exploitation methodology for file transfer, port forwarding, pivoting, shell upgrades, restricted shell escapes, credential artifacts, PowerShell history, KeePass memory dumps, Firefox profiles, ADS, and local access recovery.</td><td><a href="post-exploitation/">post-exploitation</a></td><td></td><td></td><td></td></tr><tr><td align="center"><h4><i class="fa-bookmark" style="color:$primary;">:bookmark:</i> <strong>Useful Ressources</strong></h4></td><td></td><td></td><td><a href="useful-resources/">useful-resources</a></td><td></td><td></td><td></td></tr></tbody></table>
<!-- gitbook-visits:start -->
<p align="center"><i class="fa-chart-line" style="color:$primary;">:chart-line:</i> <sub>Statistics: <strong>22,185</strong> visitors · <strong>26,820</strong> views · Updated August 13, 2026</sub></p>
<!-- gitbook-visits:end -->
<p align="center"><sub>© 2026 Jordan Macia · All rights reserved</sub></p>
