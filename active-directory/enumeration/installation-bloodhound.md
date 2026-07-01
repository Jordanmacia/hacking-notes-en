---
description: >-
  Active Directory security notes for BloodHound Installation, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
icon: magnifying-glass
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

# BloodHound Installation

{% embed url="https://github.com/SpecterOps/BloodHound-Legacy" %}

### Objective

**BloodHound** is a graph-based Active Directory analysis tool.

It can visualize:

* relationships between users, groups and machines;
* the paths of privilege;
* les sessions ;
* local administration rights;
* pathways to high-value accounts;
* Bad Active Directory configurations.

It is one of the best tools for quickly understanding security relationships in an AD domain.

### Installing Neo4j with Docker

BloodHound uses Neo4j as its graphics database.

Docker command:

<pre class="language-bash" data-overflow="wrap"><code class="lang-bash"><strong>sudo docker run \
</strong>    --name neo4j-bloodhound \
    -p 7474:7474 -p 7687:7687 \
    -d \
    -v ~/neo4j/data:/data \
    -v ~/neo4j/logs:/logs \
    --env NEO4J_AUTH=neo4j/jordanmacia\
    --env NEO4J_dbms_connector_bolt_tls_level=DISABLED \
    neo4j:4.4
</code></pre>

Points importants :

| Port | Utility |
| ------ | -------------------------------------- |
| `7474` | Interface web Neo4j                    |
| `7687` | Bolt connection used by BloodHound |

Neo4j credentials in the example:

```bash
neo4j / jordanmacia
```

<figure><img src="../../.gitbook/assets/image (3225).png" alt=""><figcaption></figcaption></figure>

### Launch BloodHound

{% code overflow="wrap" %}
```bash
bloodhound --no-sandbox &
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3226).png" alt=""><figcaption></figcaption></figure>
