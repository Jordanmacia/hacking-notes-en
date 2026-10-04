# Cheat sheet maintenance

All 97 pages now contain the complete payload selection recovered from the owner's Payload Playground site: 3,149 entries in 553 categories. Page introductions and navigation metadata remain original to this repository. Technical block labels come from the source; no additional examples are included. Source templates, partial tokens and invalid test cases are deliberately retained, not silently repaired.

Run `python .github/scripts/import-payload-playground.py --verify` to compare every code block and category with `payload-playground-source.json`. The source bundle retains exact decoded payloads and retrieval hashes. Markdown uses Unicode escapes for one lone UTF-16 surrogate and one NUL character, and logical LF line endings for four source CRLF entries; these display-only conversions are explicitly checked. This verifies source fidelity, not runtime correctness. See `source-recovery.md` for recovery and migration details.

Keep page titles, icons, slugs, README card order and SUMMARY links stable. Use an original introduction, open details groups and titled GitBook code blocks. Commands shown in pages are documentation; validation never runs them.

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

Checks cover all 97 files, README/menu/catalog order, title and description consistency, unique descriptions, icon names and shortcodes, open groups, balanced code blocks, catalog counts, introduction grammar, and unsafe shell placeholder delimiters. Example commands must remain inside their groups. A structural pass does not guarantee that every example works against every product version or that the GitBook preview renders correctly.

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
