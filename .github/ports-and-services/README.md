# Ports and Services maintenance

The public section has one landing page and 16 direct service pages. Keep service
pages flat: no per-tool pages, per-attack subpages, figures or screenshots.

`catalog.json` defines sidebar/card order, page titles, short H1 labels, port
notes, upstream references and related local writeups. The pages are original
editorial references; they are not immutable copies of another cheat-sheet site.
Keep commands focused on a distinct task and explain prerequisites, observable
results and cleanup where a check changes state. Label Bash, SQL, PowerShell
and interactive client commands separately.

`research.json` records the November 1, 2026 keyword audit of all 118 HTB Markdown
pages, including Academy material. Matches led to manual review of relevant
techniques; matching a keyword is not a claim that a writeup demonstrates every
operation in the final service page. Upstream documentation supplies additional
techniques such as SQL Server OLE Automation and PostgreSQL file access. Payload
Playground was consulted for tool discovery; its source archive is unchanged.

`migration.json` accounts for every original page: one landing page retained,
40 pages consolidated into service references, and 12 product-specific pages
retired to related existing writeups. All 52 retired physical routes have GitBook
aliases. These check local route configuration; verify actual published slugs
and HTTP behavior after GitBook sync.

The only revised shared cheat sheet is the WinRM cross-reference in
`cheat-sheets/pivoting-port-forwarding.md`. Its reviewed prose hash is updated;
the source archive, provenance hash, code blocks and their hashes are unchanged.

Run:

```text
python .github/scripts/check-ports-and-services.py
```

The check validates service coverage, flat navigation, landing cards, titled
code groups, local references, migration targets, aliases and the reviewed
pivoting page. It never runs the documented examples or connects to a service.
The dedicated GitHub workflow runs the same check. Shell examples were also
parsed with Git Bash `bash -n`; SQL and protocol behavior need matching labs to
validate execution and permissions.

## Consolidated Cheat Sheets

DNS, SMB, SNMP and Kerberos also include the 185 examples from their retired Cheat Sheets pages, grouped into the existing service workflows and complementary in-page task groups. The prior service commands, visual metadata and short startup examples are retained. Incomplete templates are explicitly labeled and use text fences; Windows command examples may use batch fences.

The four canonical pages remain discoverable through cards in Cheat Sheets. Their provenance records and redirect aliases live in `.github/cheat-sheets/service-migration.json`. The service check also verifies this migration and rejects incoming links to the four retired files. No filesystem symlinks or duplicate sidebar entries are used.
