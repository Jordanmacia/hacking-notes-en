# Owner-site source recovery

The owner requested recovery from their own Payload Playground website. Existing
Markdown is not a verified full mirror. Recovery is a separate, non-destructive
stage; running the extractor never replaces cheat sheets or updates their catalog.

## Retrieve

Requires Python 3, internet access, and no extra packages:

```powershell
python .github/scripts/recover-payload-playground.py --output .local/payload-playground-new
```

For a pilot, append `--slugs dns-enumeration xss sql-injection`. Output must be a
new directory. Requests use timeouts, bounded retries, and three workers by default
(maximum four). No remote scripts or payloads are executed.

Each snapshot contains the raw HTML responses, lossless JSON source objects, and
a manifest with URLs, retrieval times, category/payload counts, and SHA-256 hashes.
The extractor checks the index's 97 cards, each advertised payload count, visible
HTML payload content/order, and a JSON write/read round-trip. React Flight text
references and dollar escapes are decoded without evaluating JavaScript. JSON
escapes retain malformed UTF-16 fuzzing samples, too. Local evidence is ignored by
Git, not deleted; keep a separate backup if needed.

## Verify

```powershell
python .github/scripts/test-recover-payload-playground.py
```

Tests cover HTML entity decoding, multiline text, React Flight references,
literal dollar prefixes, malformed Unicode round-trips, and all available local
snapshots. A successful manifest establishes extraction fidelity, not that every
source payload is syntactically valid or works against every target.

## Adapt next

1. Require `complete: true` with 97 successful pages and no errors.
2. Match source slugs to the existing catalog's `topicReference` URLs, preserving
   local filenames, navigation order, titles, icons, and colors.
3. Keep all original payloads, category ordering, and variants. Rewrite prose
   separately; never manufacture replacement payloads or silently repair source.
4. Record source mistakes and prerequisites separately. Keep raw source intact.
5. Render into a staging directory using open details and titled GitBook code
   blocks. Re-extract those blocks and compare them with the source payload list.
6. Review the staged diff, back up existing notes, then apply the verified pages.
   Update the catalog only after migration and run structural checks again.

## Completed migration

The 97 Markdown pages now contain 3,149 source entries in 553 original categories.
Existing page headers and introductions, README cards, and SUMMARY navigation are
preserved. The source bundle `payload-playground-source.json` supports offline
verification and is separate from the local HTML evidence.

```powershell
python .github/scripts/import-payload-playground.py --verify
```

The migration script defaults to staging. With `--write`, it backs up all 97
existing pages and the catalog before replacement. The first pre-import backup
is `.local/payload-playground-migration-20261004/backup/`.

Markdown cannot preserve invalid UTF-16 or NUL bytes as readable Unicode text.
One lone surrogate and one NUL are therefore shown as `\ud800` and `\u0000`;
the exact raw code points remain in the JSON source bundle. Four CRLF-containing
entries use LF logical line endings for Markdown portability. No other payload
transformations, additions, omissions, or category changes are permitted by the
verifier. Do not treat source fidelity as a guarantee of source syntax or target
compatibility.
