---
description: >-
  Metasploit auxiliary module workflow for enumerating FTP, SMB, HTTP, MySQL, SSH, SMTP, and other exposed services.
icon: rocket
tags:
  - metasploit
  - service-enumeration
  - auxiliary-modules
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
---

# Service Enumeration with Metasploit

#### Assessment Methodology: Enumeration

1. **FTP Version Scan**
   * Search: `search type:auxiliary name:FTP`
   * Use: `auxiliary/scanner/ftp/ftp_version`
2. **FTP Credential Brute Force**
   * Use: `auxiliary/scanner/ftp/ftp_login`
3. **Checking the existence of the user "anonymous"**
   * Use: `auxiliary/scanner/ftp/anonymous`
4. **SMB Enumeration**
   * Search: `search type:auxiliary name:SMB`
   * **Version SMB**
     * Use: `auxiliary/scanner/smb/smb_version`
   * **SMB User Enumeration**
     * Use: `auxiliary/scanner/smb/smb_enumusers`
   * **SMB Share Enumeration**
     * Use: `auxiliary/scanner/smb/smb_enumshares`
   * **SMB Credential Brute Force**
     * Use: `auxiliary/scanner/smb/smb_login`
5. **HTTP Enumeration**
   * Search: `search type:auxiliary name:HTTP`
   * **Version HTTP**
     * Use: `auxiliary/scanner/http/http_version`
   * **Analysis of HTTP headers**
     * Use: `auxiliary/scanner/http/http_header`
   * **Brute force of HTTP directories**
     * Use: `auxiliary/scanner/http/dir_scanner`
   * **HTTP File Brute Force**
     * Use: `auxiliary/scanner/http/files_dir`
   * **HTTP Credential Brute Force**
     * Use: `auxiliary/scanner/http/http_login`
6. **MySQL**
   * **MySQL Version Scan**
     * Use: `auxiliary/scanner/mysql/mysql_version`
   * **MySQL Credential Brute Force**
     * Use: `auxiliary/scanner/mysql/mysql_login`
   * **MySQL Enumeration**
     * Use: `auxiliary/scanner/mysql/mysql_enum`
   * **SQL queries on MySQL tables**
     * Use: `auxiliary/scanner/mysql/mysql_sql`
   * **Dump the MySQL schema**
     * Use: `auxiliary/scanner/mysql/mysql_schemadump`
7. **SSH**
   * **SSH Version Scan**
     * Use: `auxiliary/scanner/ssh/ssh_version`
   * **SSH Credential Brute Force**
     * Use: `auxiliary/scanner/ssh/ssh_login`
   * **SSH User Enumeration**
     * Use: `auxiliary/scanner/ssh/ssh_enumusers`
8. **SMTP**
   * **SMTP Version Scan**
     * Use: `auxiliary/scanner/smtp/smtp_version`
   * **SMTP User Enumeration**
     * Use: `auxiliary/scanner/smtp/smtp_enum`
