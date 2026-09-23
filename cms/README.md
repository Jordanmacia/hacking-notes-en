---
description: >-
  CMS exploitation methodology for WordPress, Drupal, Tomcat, phpMyAdmin,
  Jenkins, admin panels, file upload RCE, LFI-to-RCE, authentication bypass,
  plugin vulnerabilities, and exposed web applications.
icon: puzzle-piece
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
    visible: false
  actions:
    visible: true
  anchors:
    visible: true
tags:
  - cms-exploitation
  - wordpress-exploitation
  - drupal-exploitation
  - tomcat-manager
  - phpmyadmin-lfi-to-rce
  - jenkins-script-console
  - admin-panel-rce
  - plugin-vulnerabilities
  - file-upload-bypass
  - authentication-bypass
  - web-shell
  - reverse-shell
  - cve-exploitation
---

# CMS Exploitation

CMS and admin panel exploitation notes focused on enumeration, authentication bypass, plugin abuse, file upload RCE, LFI-to-RCE, command execution, and reverse shell delivery.

## CMS Exploitation Workflow

1. Identify the application, framework, CMS, version, plugins, themes, modules, and exposed admin panels.
2. Enumerate users, login behavior, backup files, upload features, API routes, debug pages, and public configuration leaks.
3. Check default credentials, weak passwords, password reset flows, session handling, and authentication bypasses.
4. Validate known CVEs, plugin vulnerabilities, LFI-to-RCE chains, command injection, and file upload paths.
5. Convert access into a controlled web shell or reverse shell while preserving the exact exploit path.
6. Document credentials, payloads, proof of concept, and post-exploitation handoff clearly.

## Focused Sections

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-wordpress" style="color:$primary;">:wordpress:</i></h3></td><td><h4>WordPress</h4></td><td>WordPress pentesting notes for enumeration, WPScan, plugin discovery, xmlrpc.php brute force, authenticated RCE, vulnerable plugins, LFI, and leaked credentials.</td><td><a href="wordpress-cms-exploitation/">wordpress-cms-exploitation</a></td></tr><tr><td><h3><i class="fa-database" style="color:$primary;">:database:</i></h3></td><td><h4>phpMyAdmin</h4></td><td>phpMyAdmin exploitation notes for version-specific RCE, LFI-to-RCE, session file abuse, command injection, internal port discovery, and reverse shells.</td><td><a href="phpmyadmin-cms-exploitation/">phpmyadmin-cms-exploitation</a></td></tr><tr><td><h3><i class="fa-server" style="color:$primary;">:server:</i></h3></td><td><h4>Tomcat</h4></td><td>Apache Tomcat exploitation notes for manager access, default credential brute force, WAR payload deployment, text manager abuse, and reverse shells.</td><td><a href="tomcat-cms-exploitation/">tomcat-cms-exploitation</a></td></tr><tr><td><h3><i class="fa-drupal" style="color:$primary;">:drupal:</i></h3></td><td><h4>Drupal</h4></td><td>Drupal pentesting notes for Droopescan enumeration, password reset request manipulation, Drupal 7 RCE, CVE-2018-7602 exploitation, and reverse shells.</td><td><a href="drupal-cms-exploitation/">drupal-cms-exploitation</a></td></tr><tr><td><h3><i class="fa-floppy-disk" style="color:$primary;">:floppy-disk:</i></h3></td><td><h4>Duplicati</h4></td><td>Duplicati exploitation notes for SQLite configuration secrets, login authentication bypass, passphrase recovery, backup restore abuse, and sensitive file extraction.</td><td><a href="duplicati-cms-exploitation/">duplicati-cms-exploitation</a></td></tr><tr><td><h3><i class="fa-server" style="color:$primary;">:server:</i></h3></td><td><h4>Nostromo</h4></td><td>Nostromo exploitation notes for CVE-2019-16278 remote command execution, reverse shell delivery, HomeDirs configuration review, and protected user content discovery.</td><td><a href="nostromo-cms-exploitation/">nostromo-cms-exploitation</a></td></tr><tr><td><h3><i class="fa-helmet-safety" style="color:$primary;">:helmet-safety:</i></h3></td><td><h4>HardHat C2</h4></td><td>HardHat C2 exploitation notes for JWT authentication bypass, admin token crafting, TeamLead user creation, ImplantInteract terminal abuse, and RCE.</td><td><a href="hardhatc2-cms-exploitation/">hardhatc2-cms-exploitation</a></td></tr></tbody></table>

### Standalone Notes

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="joomla-cms-exploitation.md">joomla-cms-exploitation.md</a></td></tr><tr><td><a href="magento-cms-exploitation.md">magento-cms-exploitation.md</a></td></tr><tr><td><a href="jenkins-cms-exploitation.md">jenkins-cms-exploitation.md</a></td></tr><tr><td><a href="chamilo-cms-exploitation.md">chamilo-cms-exploitation.md</a></td></tr><tr><td><a href="pluck-cms-exploitation.md">pluck-cms-exploitation.md</a></td></tr><tr><td><a href="wonder-cms-exploitation.md">wonder-cms-exploitation.md</a></td></tr><tr><td><a href="sqlpad-cms-exploitation.md">sqlpad-cms-exploitation.md</a></td></tr><tr><td><a href="froxlor-cms-exploitation.md">froxlor-cms-exploitation.md</a></td></tr><tr><td><a href="kibana-cms-exploitation.md">kibana-cms-exploitation.md</a></td></tr><tr><td><a href="cups-cms-exploitation.md">cups-cms-exploitation.md</a></td></tr><tr><td><a href="pandora-cms-exploitation.md">pandora-cms-exploitation.md</a></td></tr><tr><td><a href="cacti-cms-exploitation.md">cacti-cms-exploitation.md</a></td></tr><tr><td><a href="umbraco-cms-exploitation.md">umbraco-cms-exploitation.md</a></td></tr><tr><td><a href="pokermax-cms-exploitation.md">pokermax-cms-exploitation.md</a></td></tr><tr><td><a href="backdrop-cms-exploitation.md">backdrop-cms-exploitation.md</a></td></tr><tr><td><a href="snowfox-cms-exploitation.md">snowfox-cms-exploitation.md</a></td></tr><tr><td><a href="nibbles-blog-cms-exploitation.md">nibbles-blog-cms-exploitation.md</a></td></tr><tr><td><a href="ghost-cms-exploitation.md">ghost-cms-exploitation.md</a></td></tr><tr><td><a href="voting-system-cms-exploitation.md">voting-system-cms-exploitation.md</a></td></tr><tr><td><a href="msfvenom-apk-exploitation.md">msfvenom-apk-exploitation.md</a></td></tr><tr><td><a href="laravel-cms-exploitation.md">laravel-cms-exploitation.md</a></td></tr><tr><td><a href="adobe-coldfusion-8-cms-exploitation.md">adobe-coldfusion-8-cms-exploitation.md</a></td></tr><tr><td><a href="helpdesk-cms-exploitation.md">helpdesk-cms-exploitation.md</a></td></tr><tr><td><a href="helpdeskz.md">helpdeskz.md</a></td></tr><tr><td><a href="apache-struts-exploitation-.action.md">apache-struts-exploitation-.action.md</a></td></tr><tr><td><a href="network-admin-panel-cms-exploitation.md">network-admin-panel-cms-exploitation.md</a></td></tr><tr><td><a href="httpfileserver-2.3-cms-exploitation.md">httpfileserver-2.3-cms-exploitation.md</a></td></tr><tr><td><a href="strapi-cms-exploitation.md">strapi-cms-exploitation.md</a></td></tr><tr><td><a href="prtg-network-monitor-cms-exploitation.md">prtg-network-monitor-cms-exploitation.md</a></td></tr><tr><td><a href="h2-database-cms-exploitation.md">h2-database-cms-exploitation.md</a></td></tr><tr><td><a href="daloradius-cms-exploitation.md">daloradius-cms-exploitation.md</a></td></tr><tr><td><a href="dolibarr-cms-exploitation.md">dolibarr-cms-exploitation.md</a></td></tr><tr><td><a href="limesurvey-cms-exploitation.md">limesurvey-cms-exploitation.md</a></td></tr><tr><td><a href="nvms-1000.md">nvms-1000.md</a></td></tr></tbody></table>
