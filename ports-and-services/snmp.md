---
title: "SNMP Cheat Sheet: Communities, OIDs and Information Disclosure"
description: "SNMP discovery, communities, useful OIDs, exposed data, SNMPv3 access and writable-agent checks."
icon: circle-nodes
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  tags:
    visible: false
---
# SNMP

<p><i class="fa-circle-nodes" style="color:cyan;">:circle-nodes:</i> <strong>161/UDP</strong></p>

**Port details:** 161/UDP for queries; 162/UDP is commonly used for traps

## Quick start

{% code title="Identify SNMP over UDP" overflow="wrap" %}
```bash
TARGET=192.0.2.10
COMMUNITY=public

sudo nmap -sU -sV -p 161 --script snmp-info "$TARGET"
```
{% endcode %}

`snmp-info` probes SNMPv3 engine information. An `open|filtered` result alone does not confirm a responding agent.

Examples below also include Windows tools, client-console instructions and optional alternatives. Replace illustrative addresses, domains and credentials before use. Blocks labeled **Reference template** need completion; they are not ready-to-run shell commands.

<details open>

<summary>Validate a community and query useful subtrees</summary>

A community selects the v1/v2c view; public is only a candidate. Use -v1 only if required. Process arguments and NET-SNMP-EXTEND-MIB output can expose credentials or jobs; the extend subtree is implementation-specific.

{% code title="Test one community with a small system subtree" overflow="wrap" %}
```bash
snmpwalk -v2c -c "$COMMUNITY" -t 2 -r 1 -On "$TARGET" 1.3.6.1.2.1.1
```
{% endcode %}

{% code title="Inspect process names, paths and arguments where exposed" overflow="wrap" %}
```bash
snmpwalk -v2c -c "$COMMUNITY" -On "$TARGET" 1.3.6.1.2.1.25.4.2.1
```
{% endcode %}

{% code title="Inspect addresses and extended-command output" overflow="wrap" %}
```bash
snmpwalk -v2c -c "$COMMUNITY" -On "$TARGET" 1.3.6.1.2.1.4.20
snmpwalk -v2c -c "$COMMUNITY" -On "$TARGET" 1.3.6.1.4.1.8072.1.3.2
```
{% endcode %}

{% code title="The system. subtree (1.3.6.1.2.1.1) is the fastest target identification" overflow="wrap" %}
```text
1.3.6.1.2.1.1.5.0
```
{% endcode %}

{% code title="Classic Windows SNMP leak; feed names straight into spraying" overflow="wrap" %}
```text
1.3.6.1.4.1.77.1.2.25
```
{% endcode %}

{% code title="Pair with 1.3.6.1.2.1.25.4.2.1.4 (hrSWRunPath) for full command lines" overflow="wrap" %}
```text
1.3.6.1.2.1.25.4.2.1.2
```
{% endcode %}

{% code title="Build a vuln list straight from installed-software versions" overflow="wrap" %}
```text
1.3.6.1.2.1.25.6.3.1.2
```
{% endcode %}

{% code title="Reveals internal services not exposed to your direct scan" overflow="wrap" %}
```text
1.3.6.1.2.1.6.13.1.3
```
{% endcode %}

{% code title="The route/ARP tables expose adjacent subnets for lateral movement" overflow="wrap" %}
```text
1.3.6.1.2.1.25.6.3.1.2 / 1.3.6.1.2.1.4.34.1.3
```
{% endcode %}

{% code title="MAC/interface mapping helps fingerprint VMs, NICs, and segments" overflow="wrap" %}
```text
1.3.6.1.2.1.2.2.1.6
```
{% endcode %}

{% code title="Free host discovery for networks you cannot scan directly" overflow="wrap" %}
```text
1.3.6.1.2.1.4.22.1.2
```
{% endcode %}

{% code title="Lower noise than a full walk; ideal for confirming specific values" overflow="wrap" %}
```bash
snmpget -v2c -c public 10.10.10.10 1.3.6.1.2.1.1.1.0
```
{% endcode %}

{% code title="Far more readable than snmpwalk for tabular MIB objects" overflow="wrap" %}
```text
snmptable -v2c -c public 10.10.10.10 hrSWRunTable
```
{% endcode %}

{% code title="Use -m ALL or install snmp-mibs-downloader to resolve vendor names" overflow="wrap" %}
```text
snmptranslate -On SNMPv2-MIB::sysDescr.0
```
{% endcode %}

{% code title="Requires the relevant MIB; otherwise use the numeric OID" overflow="wrap" %}
```bash
snmpwalk -c public -v1 10.10.10.10 hrSWInstalledName
```
{% endcode %}

{% code title="braa public@10.10.10.1-10.10.10.254 sweeps a whole /24 quickly" overflow="wrap" %}
```text
braa public@10.10.10.10:.1.3.6.*
```
{% endcode %}

{% code title="-Cc (do not check increasing OIDs) rescues partial walks" overflow="wrap" %}
```bash
snmpwalk -v2c -c public -Cc 10.10.10.10 .1
```
{% endcode %}

</details>

<details open>

<summary>SNMPv3 and access boundaries</summary>

Match the configured SNMPv3 user, security level and algorithms. v3 credentials differ from a community. Read access does not establish configuration-write access.

{% code title="Query SNMPv3 with known authPriv credentials" overflow="wrap" %}
```bash
snmpwalk -v3 -l authPriv -u audit -a SHA -A 'AUTH_PASSPHRASE' -x AES -X 'PRIV_PASSPHRASE' "$TARGET" 1.3.6.1.2.1.1
```
{% endcode %}

</details>

<details open>

<summary>Discovery, communities and bulk enumeration</summary>

Use a focused community list and an explicit target scope. Examples retain illustrative IPs and community strings; replace them. Bulk retrieval requires v2c/v3. Extend output depends on the agent implementation.

{% code title="Always UDP-scan 161 (and 162 for traps) before assuming a host has no SNMP" overflow="wrap" %}
```bash
nmap -sU -p 161 --open 10.10.10.0/24
```
{% endcode %}

{% code title="Fastest way to find a working community string; tries hundreds/sec" overflow="wrap" %}
```bash
onesixtyone -c /usr/share/seclists/Discovery/SNMP/common-snmp-community-strings.txt 10.10.10.10
```
{% endcode %}

{% code title="Scale community guessing across a whole engagement scope" overflow="wrap" %}
```bash
onesixtyone -i targets.txt -c communities.txt -o found.txt
```
{% endcode %}

{% code title="Test a candidate community and determine its effective view" overflow="wrap" %}
```bash
snmpwalk -v2c -c public 10.10.10.10 1.3.6.1.2.1.1.1.0
```
{% endcode %}

{% code title="Useful when onesixtyone is unavailable; slower but flexible" overflow="wrap" %}
```bash
hydra -P communities.txt -v target snmp
```
{% endcode %}

{% code title="snmp-brute auto-uses nselib/data/snmpcommunities.lst if no list is given" overflow="wrap" %}
```bash
nmap -sU -p 161 --script snmp-brute --script-args snmp-brute.communitiesdb=communities.txt 10.10.10.10
```
{% endcode %}

{% code title="Reference template: ILMI is a frequent default on ATM/Cisco gear; cable modems often use a serial number" overflow="wrap" %}
```text
Common defaults: public, private, manager, cisco, admin, secret, community, write, all, snmpd, default, ILMI
```
{% endcode %}

{% code title="Pipe to a file; output can be huge on routers and switches" overflow="wrap" %}
```bash
snmpwalk -v2c -c public 10.10.10.10
```
{% endcode %}

{% code title="v1 is slower (no GETBULK) but maximally compatible with old gear" overflow="wrap" %}
```bash
snmpwalk -v1 -c public 10.10.10.10 .1
```
{% endcode %}

{% code title="Prefer bulkwalk on switches/routers to cut walk time drastically" overflow="wrap" %}
```bash
snmpbulkwalk -v2c -c public 10.10.10.10
```
{% endcode %}

{% code title="-Oa avoids the &#x27;Hex-STRING:&#x27; formatting that hides readable text" overflow="wrap" %}
```bash
snmpwalk -v2c -c public -Oa 10.10.10.10 1.3.6.1.2.1.25.4.2.1.2
```
{% endcode %}

{% code title="Extend objects can leak command output or enable RCE if writable" overflow="wrap" %}
```bash
snmpwalk -v2c -c public 10.10.10.10 NET-SNMP-EXTEND-MIB::nsExtendObjects
```
{% endcode %}

{% code title="v3 levels: noAuthNoPriv, authNoPriv, authPriv (full security)" overflow="wrap" %}
```bash
snmpwalk -v3 -l authPriv -u admin -a SHA -A authPass -x AES -X privPass 10.10.10.10
```
{% endcode %}

{% code title="Reference template: Embedded devices store admin passwords in walkable config MIBs" overflow="wrap" %}
```text
snmpwalk ... 2>/dev/null | grep -iE 'pass|pwd|secret|key|cred'
```
{% endcode %}

{% code title="Default community is public; the single best first-pass tool" overflow="wrap" %}
```text
snmp-check 10.10.10.10
```
{% endcode %}

{% code title="Set -v 1 for legacy agents that reject v2c GETBULK" overflow="wrap" %}
```text
snmp-check -c private -v 2c 10.10.10.10
```
{% endcode %}

{% code title="snmp-check auto-resolves the Windows user OIDs for you" overflow="wrap" %}
```text
snmp-check 10.10.10.10 | grep -A20 'User accounts'
```
{% endcode %}

{% code title="Add snmp-interfaces and snmp-win32-software for fuller coverage" overflow="wrap" %}
```bash
nmap -sU -p 161 --script snmp-info,snmp-sysdescr,snmp-processes,snmp-win32-users,snmp-netstat 10.10.10.10
```
{% endcode %}

{% code title="Shares and service names often reveal high-value targets" overflow="wrap" %}
```bash
nmap -sU -p 161 --script snmp-win32-services,snmp-win32-shares 10.10.10.10
```
{% endcode %}

{% code title="Pairs with auxiliary/scanner/snmp/snmp_login for brute forcing" overflow="wrap" %}
```text
msf6 > use auxiliary/scanner/snmp/snmp_enum
```
{% endcode %}

</details>

<details open>

<summary>Writable communities and configuration</summary>

Read/write rights depend on the OID view and agent policy. A sysContact write proves permission on that object only: record its old value and restore it. Cisco copy operations need a complete row and transfer configuration. Interface shutdown is disruptive. Partial templates are reference notes, not complete executable commands.

{% code title="Test write permission on sysContact and restore its old value" overflow="wrap" %}
```text
snmpset -v2c -c private 10.10.10.10 1.3.6.1.2.1.1.4.0 s pwned
```
{% endcode %}

{% code title="Classic Cisco RW abuse: dump or replace the full device config" overflow="wrap" %}
```text
snmpset -v1 -c private 10.10.10.10 1.3.6.1.4.1.9.9.96.1.1.1.1.2.111 i 1
```
{% endcode %}

{% code title="Reference template: Writable LanMgr OIDs are a path from SNMP to system compromise" overflow="wrap" %}
```text
snmp_enum_users via 1.3.6.1.4.1.77.1.2.25 then snmpset to add account
```
{% endcode %}

{% code title="Reference template: Review writable extend configuration and execution prerequisites" overflow="wrap" %}
```text
snmpset -v2c -c private 10.10.10.10 'nsExtendStatus."command"' = createAndGo nsExtendCommand."command" = /bin/sh ...
```
{% endcode %}

{% code title="vacmAccessTable reveals exactly how far each community reaches" overflow="wrap" %}
```bash
snmpwalk -v2c -c private 10.10.10.10 1.3.6.1.6.3.16.1.2
```
{% endcode %}

{% code title="Administrative example: disable an interface (disruptive)" overflow="wrap" %}
```text
snmpset -v2c -c private 10.10.10.10 ifAdminStatus.2 i 2
```
{% endcode %}

</details>

## Troubleshooting

| Symptom | Check next |
| --- | --- |
| Timeout | Check UDP reachability, version, community or v3 parameters, and source-address restrictions. |
| No Such Object | The agent may not implement that MIB or may hide it from this view. |
| Unknown Object Identifier locally | Use numeric OIDs and `-On`; missing local MIB files do not prove missing remote data. |

## References and next steps

- [Net-SNMP snmpwalk](https://www.net-snmp.org/docs/man/snmpwalk.html)
- [Net-SNMP authentication options](https://www.net-snmp.org/docs/man/snmpcmd.html)
- [Nmap SNMPv3 discovery](https://nmap.org/nsedoc/scripts/snmp-info.html)
