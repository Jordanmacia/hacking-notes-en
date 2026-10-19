# Cheat sheet maintenance

All 97 pages now contain the complete payload selection recovered from the owner's Payload Playground site: 3,149 entries in 553 categories. Page introductions and navigation metadata remain original to this repository. Technical block labels come from the source; no additional examples are included. Source templates, partial tokens and invalid test cases are deliberately retained, not silently repaired.

Run `python .github/scripts/import-payload-playground.py --verify` to compare every code block and category with `payload-playground-source.json`. The source bundle retains exact decoded payloads and retrieval hashes. Markdown uses Unicode escapes for one lone UTF-16 surrogate and one NUL character, and logical LF line endings for four source CRLF entries; these display-only conversions are explicitly checked. This verifies source fidelity, not runtime correctness. See `source-recovery.md` for recovery and migration details.

Keep existing leaf page titles, icons, file paths, slugs and payloads stable. Use an original introduction, open details groups and titled GitBook code blocks. Commands shown in pages are documentation; validation never runs them.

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

Do not reorder `catalog.json` or `payload-playground-source.json` to match the
sidebar. Their historical array order pairs each page with its verified source;
navigation order belongs only to the category manifest and rendered navigation.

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

The command verifies source fidelity before/after and backs up the pages locally.

## Repeatable rendering

Author structured JSON following `example.json`, then preview:

```powershell
pwsh -File .github/scripts/render-cheat-sheet.ps1 -InputFile .github/cheat-sheets/example.json -PageFile cheat-sheets/cloud-security.md
```

The renderer preserves existing YAML metadata. Add `-Write` to replace the page body after review. The supplied example demonstrates the format and is not the complete Cloud Security page.

## Catalog validation

```powershell
pwsh -File .github/scripts/check-cheat-sheets.ps1 -RequireComplete
```

Checks cover all 97 files, category manifest coverage and uniqueness, homepage/category card order, exact sidebar parent-child relationships, category metadata, GitBook card table styles, previous-route fallback coverage, title and description consistency, unique descriptions, icon names and shortcodes, open groups, balanced code blocks, catalog counts, introduction grammar, and unsafe shell placeholder delimiters. Catalog membership must match the navigation; catalog/source order remains independently enforced by the source verifier. Example commands must remain inside their groups. A structural pass does not guarantee that every example works against every product version or that the GitBook preview renders correctly.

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
