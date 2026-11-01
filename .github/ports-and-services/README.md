# Ports and Services maintenance

The public section has one landing page and 16 direct service pages. Each page
uses `port - service` for its frontmatter title, H1, card and sidebar label. Sort
by the first displayed port. Do not create tool or attack subpages.

`catalog.json` defines the display order, numbered titles, descriptions, matching
icons/colors, transport badges and compatibility aliases. Research sources and
writeup provenance remain in this maintenance catalog; there is no public
References or next-steps block.

The owner requested the `focused-services-v2` edition: useful commands grouped by
task, 4–16 blocks per service, with only essential prerequisites. Do not restore
Quick start, Troubleshooting, shared workflow sections, incomplete templates,
long lists of equivalent tools, or screenshots. Put required variables in the
first service command. Label SQL, PowerShell and client-console syntax accurately.

`migration.json` accounts for all 53 original Ports and Services pages. Retired
routes resolve to their service page or an existing related writeup.

The four retired Cheat Sheets pages (DNS, SMB, SNMP and Kerberos) still resolve
to their single service pages. Their 185 raw source examples remain in the
immutable recovered archive. `service-migration.json` records the source hash
and editorial decision for every example, alongside hashes of the selected
published commands. Omitted examples need an explanation; the newer focused
edition does not require all historical alternatives to remain published.

Cheat Sheets category cards link to those same numbered pages, without duplicate
SUMMARY entries or filesystem symlinks. Keep their labels, descriptions and icons
synchronized when changing service metadata.

Run:

```text
python .github/scripts/check-ports-and-services.py
python .github/scripts/test-service-migration.py
```

These checks never run the commands or connect to a service. Shell examples can
also be parsed with `bash -n`. Actual authentication, SQL permissions and command
execution require suitable labs. GitBook's published slug/redirect behavior must
be checked after sync; local validation checks file targets and route mappings.
