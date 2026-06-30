---
icon: diagram-project
---

# Installation de BloodHound

{% embed url="https://github.com/SpecterOps/BloodHound-Legacy" %}

### Objectif

**BloodHound** est un outil graphique d’analyse Active Directory basé sur des graphes.

Il permet de visualiser :

* les relations entre utilisateurs, groupes et machines ;
* les chemins de privilèges ;
* les sessions ;
* les droits d’administration locale ;
* les chemins vers les comptes à haute valeur ;
* les mauvaises configurations Active Directory.

C’est l’un des meilleurs outils pour comprendre rapidement les relations de sécurité dans un domaine AD.

### Installation de Neo4j avec Docker

BloodHound utilise Neo4j comme base de données graphique.

Commande Docker :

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

| Port   | Utilité                                |
| ------ | -------------------------------------- |
| `7474` | Interface web Neo4j                    |
| `7687` | Connexion Bolt utilisée par BloodHound |

Identifiants Neo4j dans l’exemple :

```bash
neo4j / jordanmacia
```

<figure><img src="../../.gitbook/assets/image (3225).png" alt=""><figcaption></figcaption></figure>

### Lancer BloodHound

{% code overflow="wrap" %}
```bash
bloodhound --no-sandbox &
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3226).png" alt=""><figcaption></figcaption></figure>
