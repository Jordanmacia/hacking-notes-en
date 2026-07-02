$ErrorActionPreference = "Stop"

$Root = (Resolve-Path ".").Path
$Section = Join-Path $Root "active-directory"

$SlugMap = [ordered]@{
  "fondamentaux.md" = "fundamentals.md"
  "laboratoire.md" = "lab-setup.md"
  "descripteurs-de-securite-acl-et-controle-des-permissions-dans-active-directory" = "acl-security-descriptors-and-permissions"
  "affichage-lisible-des-acl.md" = "readable-acl-display.md"
  "analyse-avec-bloodhound.md" = "bloodhound-analysis.md"
  "conversion-des-sid-en-noms-lisibles.md" = "sid-to-name-conversion.md"
  "creation-dun-environnement-vulnerable-avec-vulnad.md" = "vulnerable-environment-with-vulnad.md"
  "difference-entre-acl-dacl-sacl-et-ace.md" = "difference-between-acl-dacl-sacl-and-ace.md"
  "droits-sensibles-a-identifier.md" = "sensitive-rights-to-identify.md"
  "exploitation-dcsync.md" = "dcsync-exploitation.md"
  "identification-des-acl-vulnerables.md" = "vulnerable-acl-identification.md"
  "introduction-aux-descripteurs-de-securite.md" = "security-descriptors-introduction.md"
  "permissions-audit-et-entrees-de-permissions.md" = "permissions-audit-and-permission-entries.md"
  "quest-ce-quune-acl.md" = "what-is-an-acl.md"
  "scan-des-acl-avec-invoke-aclscanner.md" = "acl-scan-with-invoke-aclscanner.md"
  "analyse-dans-bloodhound.md" = "bloodhound-analysis.md"
  "collecte-avec-sharphound.md" = "sharphound-collection.md"
  "enumeration-de-la-foret.md" = "forest-enumeration.md"
  "enumeration-des-acl-active-directory.md" = "active-directory-acl-enumeration.md"
  "enumeration-des-gpo.md" = "gpo-enumeration.md"
  "enumeration-des-groupes-du-domaine.md" = "domain-group-enumeration.md"
  "enumeration-des-ordinateurs-du-domaine.md" = "domain-computer-enumeration.md"
  "enumeration-des-partages-reseau.md" = "network-share-enumeration.md"
  "enumeration-des-unites-organisationnelles.md" = "organizational-unit-enumeration.md"
  "enumeration-des-utilisateurs-du-domaine.md" = "domain-user-enumeration.md"
  "enumeration-distante-de-sam.md" = "remote-sam-enumeration.md"
  "enumeration-locale-de-la-machine.md" = "local-machine-enumeration.md"
  "enumeration-ntds-et-controleurs-de-domaine.md" = "ntds-and-domain-controller-enumeration.md"
  "impacket-et-rpcclient.md" = "impacket-and-rpcclient.md"
  "installation-bloodhound.md" = "bloodhound-installation.md"
  "module-active-directory-powershell.md" = "active-directory-powershell-module.md"
  "recherche-dacces-administrateur-local.md" = "local-admin-access-discovery.md"
  "identifiants" = "credentials"
  "acces-aux-identifiants-en-memoire-lsass.md" = "lsass-memory-credential-access.md"
  "autenticacion-y-autorizacion-en-windows.md" = "windows-authentication-and-authorization.md"
  "authentification-interactive.md" = "interactive-authentication.md"
  "authentification-non-interactive.md" = "non-interactive-authentication.md"
  "difference-entre-sam-lsass-lsa-et-mscache.md" = "difference-between-sam-lsass-lsa-and-mscache.md"
  "dump-de-la-base-sam.md" = "sam-database-dump.md"
  "dump-des-credentials-cache-avec-mimikatz.md" = "cached-credential-dump-with-mimikatz.md"
  "dump-lsass-et-sam-sous-windows.md" = "lsass-and-sam-dump-on-windows.md"
  "dump-lsass-via-le-gestionnaire-des-taches.md" = "lsass-dump-via-task-manager.md"
  "exemple-de-privilege-local.md" = "local-privilege-example.md"
  "extraction-depuis-linux.md" = "extraction-from-linux.md"
  "extraction-mscache-depuis-les-ruches-de-registre.md" = "mscache-extraction-from-registry-hives.md"
  "extraction-sam-avec-fichiers-de-registre.md" = "sam-extraction-from-registry-files.md"
  "identifiants-de-domaine-mis-en-cache-mscache.md" = "cached-domain-credentials-mscache.md"
  "observation-avec-logonsessions.md" = "observation-with-logonsessions.md"
  "observation-des-logon-sessions.md" = "logon-session-observation.md"
  "observation-des-tokens-avec-process-explorer.md" = "token-observation-with-process-explorer.md"
  "token-principal-et-token-dimpersonation.md" = "primary-and-impersonation-tokens.md"
  "activer-la-vulnerabilite-as-rep-via-une-acl.md" = "enable-as-rep-vulnerability-via-acl.md"
  "as-rep-roasting-avec-rubeus.md" = "as-rep-roasting-with-rubeus.md"
  "as-rep-roasting-avec-wireshark.md" = "as-rep-roasting-with-wireshark.md"
  "as-rep-roasting-depuis-linux.md" = "as-rep-roasting-from-linux.md"
  "composants-cles-de-kerberos.md" = "kerberos-key-components.md"
  "creation-dun-compte-de-service-pour-le-lab.md" = "service-account-creation-for-lab.md"
  "difference-entre-as-rep-roasting-et-kerberoasting.md" = "difference-between-as-rep-roasting-and-kerberoasting.md"
  "enumeration-dutilisateurs-avec-kerberos.md" = "kerberos-user-enumeration.md"
  "enumerer-les-utilisateurs-vulnerables-a-as-rep-roasting.md" = "enumerate-users-vulnerable-to-as-rep-roasting.md"
  "fonctionnement-general-de-kerberos.md" = "general-kerberos-flow.md"
  "installation-de-rubeus.md" = "rubeus-installation.md"
  "kerberoasting-avec-impacket.md" = "kerberoasting-with-impacket.md"
  "kerberoasting-avec-rubeus.md" = "kerberoasting-with-rubeus.md"
  "kerberoasting-via-modification-dun-spn.md" = "kerberoasting-via-spn-modification.md"
  "observation-de-kerberos-avec-wireshark.md" = "kerberos-observation-with-wireshark.md"
  "password-spraying-avec-kerberos.md" = "password-spraying-with-kerberos.md"
  "protocole-kerberos.md" = "kerberos-protocol.md"
  "tgs-rep-roasting-ou-kerberoasting.md" = "tgs-rep-roasting-or-kerberoasting.md"
  "mouvement-lateral" = "lateral-movement"
  "kerberos-golden-ticket-et-silver-ticket.md" = "kerberos-golden-ticket-and-silver-ticket.md"
  "pass-the-hash-sous-linux.md" = "pass-the-hash-on-linux.md"
  "pass-the-hash-sous-windows.md" = "pass-the-hash-on-windows.md"
  "credentials-de-domaine-mis-en-cache-mscache.md" = "cached-domain-credentials-mscache.md"
  "acces-aux-credentials-en-memoire-lsass.md" = "lsass-memory-credential-access.md"
}

function Convert-Route([string]$Value) {
  $result = $Value
  foreach ($entry in $SlugMap.GetEnumerator()) {
    $result = $result.Replace($entry.Key, $entry.Value)
  }
  return $result
}

$MarkdownFiles = Get-ChildItem -Path $Root -Recurse -File -Filter "*.md" |
  Where-Object { $_.FullName -notmatch "\\.git\\" -and $_.FullName -notmatch "\\.agents\\" }

foreach ($file in $MarkdownFiles) {
  $text = Get-Content -Raw -LiteralPath $file.FullName -Encoding UTF8
  $updated = Convert-Route $text
  if ($updated -ne $text) {
    Set-Content -LiteralPath $file.FullName -Value $updated -NoNewline -Encoding UTF8
  }
}

$FilesToMove = Get-ChildItem -Path $Section -Recurse -File -Filter "*.md" |
  Sort-Object { $_.FullName.Length } -Descending

foreach ($file in $FilesToMove) {
  $relative = $file.FullName.Substring($Root.Length + 1).Replace("\", "/")
  $newRelative = Convert-Route $relative
  if ($newRelative -eq $relative) {
    continue
  }
  $destination = Join-Path $Root ($newRelative.Replace("/", [IO.Path]::DirectorySeparatorChar))
  $parent = Split-Path -Parent $destination
  if (-not (Test-Path -LiteralPath $parent)) {
    New-Item -ItemType Directory -Path $parent | Out-Null
  }
  if (Test-Path -LiteralPath $destination) {
    throw "Destination already exists: $newRelative"
  }
  Move-Item -LiteralPath $file.FullName -Destination $destination
  Write-Output "$relative -> $newRelative"
}

Get-ChildItem -Path $Section -Recurse -Directory |
  Sort-Object { $_.FullName.Length } -Descending |
  ForEach-Object {
    if (-not (Get-ChildItem -LiteralPath $_.FullName -Force)) {
      Remove-Item -LiteralPath $_.FullName
    }
  }
