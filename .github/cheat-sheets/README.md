# Cheat sheet maintenance

The catalog retains 98 provenance records: 97 recovered source mappings and the original Password Recovery guide. There are 94 local cheat-sheet pages: 87 exact-source pages, six reviewed editorial editions and Password Recovery. Four source records use `publishedFile` to resolve DNS, SMB, SNMP and Kerberos to their single pages in Ports and Services. Their 185 source examples remain archived and have explicit editorial decisions; the published service pages now select essential commands from those examples and the newer workflows. The duplicate Markdown pages are retired. The immutable archive still contains all 3,149 entries in 553 groups. Published totals are reported separately from that baseline.

Run `python .github/scripts/import-payload-playground.py --verify` to verify the pinned archive, exact-source pages, and reviewed editions. The source bundle retains exact decoded payloads and retrieval hashes. Original display conversions use Unicode escapes for one lone UTF-16 surrogate and one NUL character, and logical LF line endings for four source CRLF entries. These checks verify provenance and reviewed content, not runtime correctness. See `source-recovery.md` for the historical recovery details; that original import predates the reviewed editions documented below.

Keep leaf page labels short, and keep icons and file paths stable. Full page titles
use the catalog's SEO titles; `displayTitle` is the short H1 and `linkTitle` uses
the same short name for navigation and category cards. Preserve source payloads in the 87 exact-source
pages; maintain the reviewed edition manifest for approved editorial pages. Use an
original introduction, open details groups and titled GitBook code blocks.
Commands shown in pages are documentation; validation never runs them.

## Page titles and navigation labels

Every catalog page has a unique full `title`, short `displayTitle` and matching
`linkTitle`. Quote the full title in YAML frontmatter (colons require quoting),
use `displayTitle` for the H1, and write its SUMMARY entry as
`[Full title](page.md "Short link title")`. Set `layout.title.visible: true` so
GitBook displays the page title. The first H1 becomes the page title during import;
it is not an independent body heading when the page title is hidden.
Category cards use the short title. The structural checker verifies all names,
the visible page title, card labels and quoted navigation labels independently.

`routeAliases` records fallback paths for each page: existing flat file routes,
old short-title slugs, and paths derived from the category/file names and the
pre-change SUMMARY parent titles. Every alias must map to the same unchanged file
in `.gitbook.yaml`. These are compatibility aliases, not an inventory of verified
published URLs. Git Sync does not document a frontmatter slug-pinning field.
Before publishing a title migration, verify the live slugs in GitBook and pin them
through **Edit title & slug**, or confirm the fallback behavior in a site preview.
Changing a title can change a slug even when its file path is unchanged.

## Reviewed editorial editions

Six catalog entries carry `edition: "post-exploitation-migration-v1"`:
Post-Exploitation, Pivoting & Port Forwarding, Chisel, Digital Forensics,
Linux Privilege Escalation, and Metasploit. Their original `sourcePayloadSha256`
and `topicReference` continue to identify the archived source, not the current
published examples. Never replace those provenance fields with editorial hashes.

`editorial-pages.json` must match those six editions exactly. Each entry records
its original source hash, decoded ordered group titles, ordered SHA-256 hashes
of raw code payloads, and a full-content SHA-256 hash. Text and payload hashes
normalize CRLF to LF only. Missing editions, missing/extra manifest entries,
changed examples, changed groups and unreviewed prose changes fail validation.
After an explicitly approved editorial revision, regenerate the manifest and
update catalog example/group counts together. Do not add edition flags merely to
bypass source verification.

The source archive's LF-normalized SHA-256 is pinned in the verifier. All 97
original source mappings, payload hashes and the 3,149-entry baseline remain
verified even for reviewed pages. Snapshot regeneration reconstructs and checks
the archive but never overwrites it; reviewed page text and published catalog
counts are retained rather than replaced with their old source versions.

## Category navigation

`categories.json` defines the ten categories and their display order. Each category
has a unique `slug`, `title`, `icon`, `color`, `description`, and an ordered `pages`
array containing existing `cheat-sheets/<slug>.md` paths. Assign every leaf page
exactly once. The root Cheat Sheets README links to the category landing pages in
`cheat-sheets/categories/`; each landing page reuses the existing GitBook card
table format, page descriptions, icons and colors, with `../<slug>.md` targets.

Keep homepage category cards, landing-page cards and `SUMMARY.md` synchronized
with the manifest. The sidebar has exactly one added level: Cheat Sheets →
category → existing page. Category icons come from landing-page frontmatter;
homepage cards use the same icon, description and category color.
Each category must have a distinct color. All leaf cards in a category use its
manifest color too. The palette includes GitBook's theme-neutral `$tint` color.

Do not reorder imported entries in `catalog.json` or change
`payload-playground-source.json` to match the sidebar. Their historical array
order pairs each imported page with its verified source; navigation order belongs
only to the category manifest and rendered navigation. New original catalog
entries require `origin: "original"`, title, file, status and exact example/group
counts, with no `sourcePayloadSha256` or `topicReference`. Source verification
selects the 97 imported entries by `sourcePayloadSha256`, preserving their order
and checking their archived hashes, mappings and all 3,149 archived payloads.
Published reviewed editions are checked against their editorial manifest instead
of being compared to the original source payloads. The structural checker
derives total page coverage from the catalog and also checks original pages.

### Password Attacks consolidation

`cheat-sheets/password-recovery.md` contains the original recovery workflows. Hydra,
Hashcat, Password Spraying and CeWL stay in their existing cheat sheets. The
fourteen old Password Attacks technique pages and their index were removed;
`password-attacks-migration.json` records their fifteen fallback routes and the
existing pages that retain their useful commands and complete lab examples.
PBKDF2, OpenSSL AES and local sucrack workflows remain in the Titanic, Hawk and
Delivery writeups. Keep the referenced writeups and their shared assets.

### Post Exploitation consolidation

The 15 old technique pages and their index are replaced by the existing cheat
sheets and complete lab writeups. `post-exploitation-migration.json` is required
and records all 16 removed source files, destination pages, retained examples,
and topic coverage with an existing heading anchor or a literal evidence string.
Destinations must exist in `SUMMARY.md`; all old source files must be absent.
Keep shared screenshots used by retained writeups. The root GitBook configuration
also retains each previous route as a fallback to the selected destination.

Nested GitBook navigation can change published routes even when repository file
paths stay the same. The root `.gitbook.yaml` keeps the existing root and
structure settings and adds 97 Git Sync fallback redirects from previous
`cheat-sheets/<slug>` routes to the unchanged source files. These resolve through
GitBook to each page's current location; they do not establish permanent public
HTTP redirects for SEO.

Before publishing, compare `url-migration.csv` (`source`, `expected_destination`,
`page`) with the actual GitBook preview and published routes. Its expected paths
cannot account for unpublished custom slugs or site prefixes. Configure public permanent
308 redirects in the site's settings where needed after checking the final
routes. The inventory is a review artifact, not a ready-to-import site redirect
CSV. Local checks validate fallback route coverage; they cannot prove published
URLs or live HTTP redirect behavior.

## Syntax highlighting

GitBook reads the language after the opening triple backticks. The source importer
assigns conservative snippet-level language tags: command invocations such as
`python3 -c ...` are Bash, whereas Python source is `python`. Requests are `http`,
and URLs, encoded strings, tool-console instructions and ambiguous fragments stay
`text`. Language selection does not mean the source example is executable as-is;
source placeholders and negative tests remain unchanged.

To update only fence language tags, preserving all existing prose and payloads:

```powershell
python .github/scripts/import-payload-playground.py --apply-languages
```

The command verifies provenance before/after and backs up modified pages locally.
It skips the six reviewed editorial pages, including their fence languages,
because their reviewed full-content hashes cover the complete Markdown.

## Repeatable rendering

Author structured JSON following `example.json`, then preview:

```powershell
pwsh -File .github/scripts/render-cheat-sheet.ps1 -InputFile .github/cheat-sheets/example.json -PageFile cheat-sheets/cloud-security.md
```

The renderer preserves existing YAML metadata. Add `-Write` to replace the page body after review. It is a manual authoring helper; it does not update editorial review hashes. The supplied example demonstrates the format and is not the complete Cloud Security page.

## Catalog validation

```powershell
pwsh -File .github/scripts/check-cheat-sheets.ps1 -RequireComplete
```

Checks cover every catalog file, category manifest coverage and uniqueness, homepage/category card order, exact sidebar parent-child relationships, category metadata, GitBook card table styles, previous-route fallback coverage, title and description consistency, unique descriptions, icon names and shortcodes, open groups, balanced code blocks, catalog counts, introduction grammar, and unsafe shell placeholder delimiters. Legacy fallback coverage remains required for the 97 imported sheets; new original pages do not need a previous-route alias. Additional fallback aliases must target existing pages linked in `SUMMARY.md`. When present, `password-attacks-migration.json` must describe all 15 retired Password Attacks pages, match their fallback mappings, and point to existing retained example files. This includes examples retained in writeups as well as Password Recovery. Catalog membership must match the navigation; imported catalog/source order remains independently enforced by the source verifier. Example commands must remain inside their groups. A structural pass does not guarantee that every example works against every product version or that the GitBook preview renders correctly.

Post Exploitation validation additionally requires exact coverage of its 16 old
pages, their fallback mappings, removal of the sources, and valid topic coverage
in existing sidebar destinations. The Python verifier separately checks the
immutable source archive and all six editorial content manifests.

## Platform documentation used for original examples

- [kubectl](https://kubernetes.io/docs/reference/kubectl/quick-reference/)
- [AWS CLI identity](https://docs.aws.amazon.com/cli/latest/reference/sts/get-caller-identity.html)
- [Google Cloud IAM](https://docs.cloud.google.com/sdk/gcloud/reference/projects/get-iam-policy)
- [Azure role assignments](https://learn.microsoft.com/en-us/cli/azure/role/assignment)
- [Docker inspection](https://docs.docker.com/reference/cli/docker/inspect/)
- [GitHub Actions security](https://docs.github.com/en/actions/reference/security/secure-use)
- [Android Debug Bridge](https://developer.android.com/tools/adb)
- [JWS compact serialization and unsigned examples](https://www.rfc-editor.org/rfc/rfc7515.html)
- [JWK symmetric-key encoding](https://www.rfc-editor.org/rfc/rfc7518.html#section-6.4.1)
- [DOM HTML parsing](https://developer.mozilla.org/en-US/docs/Web/API/Element/innerHTML)
- [Window name as a data property](https://developer.mozilla.org/en-US/docs/Web/API/Window/name)

## Service consolidation

`service-migration.json` records the four retired cheat-sheet paths, their published service destinations, original source hashes, retained/omitted editorial decisions and final selected-command page hashes. Keep `publishedFile` on those four historical catalog records; do not restore the removed files or overwrite the merged service pages from a snapshot. The source importer skips retired files during staging and language-only regeneration while still verifying all 97 original source mappings.

Category `pages` arrays contain only local cheat sheets. `linkedServices` arrays contain canonical Ports and Services destinations, rendered as cards with the destination page's title, description, icon and color. These cards are cross-references, not extra SUMMARY entries. `cardDescription` lets a category card keep its concise homepage copy while its own page retains a fuller description.

Run `python .github/scripts/check-service-migration.py` and `python .github/scripts/test-service-migration.py` to check source decisions, selected command integrity, archived-source integrity, cross-section cards, aliases and accidental recreation of retired pages. The focused-services-v2 edition removes incomplete templates, redundant alternatives and domain-wide techniques from the published service pages, as requested by the owner. The original archive is unchanged.
