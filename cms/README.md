---
description: >-
  CMS exploitation notes for WordPress, Drupal, Tomcat, phpMyAdmin, Jenkins, admin panels, and web application takeover paths.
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
    visible: true
  actions:
    visible: true
---

# CMS Exploitation

CMS, admin panel, and exposed web application notes focused on enumeration, authentication bypass, file upload abuse, LFI-to-RCE, plugin exploitation, and reverse shell delivery.

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-wordpress" style="color:$primary;">:wordpress:</i></h3></td><td><h4>WordPress</h4></td><td>Enumeration, plugin LFI, xmlrpc.php brute force, authenticated RCE, and leaked credentials.</td><td><a href="wordpress-cms-exploitation/">wordpress-cms-exploitation/</a></td></tr><tr><td><h3><i class="fa-drupal" style="color:$primary;">:drupal:</i></h3></td><td><h4>Drupal</h4></td><td>Scanner usage, request manipulation, Drupalgeddon-style RCE, and reverse shell workflows.</td><td><a href="drupal-cms-exploitation/">drupal-cms-exploitation/</a></td></tr><tr><td><h3><i class="fa-server" style="color:$primary;">:server:</i></h3></td><td><h4>Tomcat</h4></td><td>Manager access, weak credentials, WAR deployment, and reverse shell payloads.</td><td><a href="tomcat-cms-exploitation/">tomcat-cms-exploitation/</a></td></tr><tr><td><h3><i class="fa-database" style="color:$primary;">:database:</i></h3></td><td><h4>phpMyAdmin</h4></td><td>Version-specific RCE, LFI-to-RCE, command execution, and internal service discovery.</td><td><a href="phpmyadmin-cms-exploitation/">phpmyadmin-cms-exploitation/</a></td></tr><tr><td><h3><i class="fa-helmet-safety" style="color:$primary;">:helmet-safety:</i></h3></td><td><h4>HardHat C2</h4></td><td>JWT authentication bypass, TeamLead user creation, and implant terminal command execution.</td><td><a href="hardhatc2-cms-exploitation/">hardhatc2-cms-exploitation/</a></td></tr><tr><td><h3><i class="fa-floppy-disk" style="color:$primary;">:floppy-disk:</i></h3></td><td><h4>Duplicati</h4></td><td>SQLite secrets, passphrase recovery, backup restore abuse, and sensitive file extraction.</td><td><a href="duplicati-cms-exploitation/">duplicati-cms-exploitation/</a></td></tr><tr><td><h3><i class="fa-server" style="color:$primary;">:server:</i></h3></td><td><h4>Nostromo</h4></td><td>CVE-2019-16278 RCE and HomeDirs enumeration for protected user content.</td><td><a href="nostromo-cms-exploitation/">nostromo-cms-exploitation/</a></td></tr><tr><td><h3><i class="fa-gears" style="color:$primary;">:gears:</i></h3></td><td><h4>Jenkins</h4></td><td>Groovy Script Console command execution and reverse shell delivery.</td><td><a href="jenkins-cms-exploitation.md">jenkins-cms-exploitation.md</a></td></tr></tbody></table>

## Notes

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="adobe-coldfusion-8-cms-exploitation.md">adobe-coldfusion-8-cms-exploitation.md</a></td></tr><tr><td><a href="apache-struts-exploitation-.action.md">apache-struts-exploitation-.action.md</a></td></tr><tr><td><a href="backdrop-cms-exploitation.md">backdrop-cms-exploitation.md</a></td></tr><tr><td><a href="cacti-cms-exploitation.md">cacti-cms-exploitation.md</a></td></tr><tr><td><a href="chamilo-cms-exploitation.md">chamilo-cms-exploitation.md</a></td></tr><tr><td><a href="cups-cms-exploitation.md">cups-cms-exploitation.md</a></td></tr><tr><td><a href="daloradius-cms-exploitation.md">daloradius-cms-exploitation.md</a></td></tr><tr><td><a href="dolibarr-cms-exploitation.md">dolibarr-cms-exploitation.md</a></td></tr><tr><td><a href="froxlor-cms-exploitation.md">froxlor-cms-exploitation.md</a></td></tr><tr><td><a href="ghost-cms-exploitation.md">ghost-cms-exploitation.md</a></td></tr><tr><td><a href="h2-database-cms-exploitation.md">h2-database-cms-exploitation.md</a></td></tr><tr><td><a href="helpdesk-cms-exploitation.md">helpdesk-cms-exploitation.md</a></td></tr><tr><td><a href="httpfileserver-2.3-cms-exploitation.md">httpfileserver-2.3-cms-exploitation.md</a></td></tr><tr><td><a href="joomla-cms-exploitation.md">joomla-cms-exploitation.md</a></td></tr><tr><td><a href="kibana-cms-exploitation.md">kibana-cms-exploitation.md</a></td></tr><tr><td><a href="laravel-cms-explotation.md">laravel-cms-explotation.md</a></td></tr><tr><td><a href="limesurvey-cms-exploitation.md">limesurvey-cms-exploitation.md</a></td></tr><tr><td><a href="magento-cms-exploitation.md">magento-cms-exploitation.md</a></td></tr><tr><td><a href="msfvenom-apk-exploitation.md">msfvenom-apk-exploitation.md</a></td></tr><tr><td><a href="network-admin-panel-cms-exploitation.md">network-admin-panel-cms-exploitation.md</a></td></tr><tr><td><a href="nibbles-blog-cms-exploitation.md">nibbles-blog-cms-exploitation.md</a></td></tr><tr><td><a href="pandora-cms-exploitation.md">pandora-cms-exploitation.md</a></td></tr><tr><td><a href="pluck-cms-exploitation.md">pluck-cms-exploitation.md</a></td></tr><tr><td><a href="pokermax-cms-exploitation.md">pokermax-cms-exploitation.md</a></td></tr><tr><td><a href="prtg-network-monitor-cms-exploitation.md">prtg-network-monitor-cms-exploitation.md</a></td></tr><tr><td><a href="snowfox-cms-exploitation.md">snowfox-cms-exploitation.md</a></td></tr><tr><td><a href="sqlpad-cms-exploitation.md">sqlpad-cms-exploitation.md</a></td></tr><tr><td><a href="strapi-cms-explotation.md">strapi-cms-explotation.md</a></td></tr><tr><td><a href="umbraco-cms-exploitation.md">umbraco-cms-exploitation.md</a></td></tr><tr><td><a href="voting-system-cms-exploitation.md">voting-system-cms-exploitation.md</a></td></tr><tr><td><a href="wonder-cms-exploitation.md">wonder-cms-exploitation.md</a></td></tr></tbody></table>
