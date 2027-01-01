# Repository guide

Start with the [README](README.md), the [local build and checks](CONTRIBUTING.md#check-your-change),
and the [publishing and rollback guide](PUBLISHING.md). The portal assembles released Core and
Spring docs and owns the site shell. Product repositories own consumer guides and API contracts.

## Assembly

- Edit portal sources under [`docs/`](docs/) and use native [MkDocs configuration](mkdocs.yml).
  Treat `build/` and `site/` as generated. Use product `nav.yml` manifests and leave product Markdown intact.
- Keep release assets immutable. Validate provenance and use the highest numeric docs revision.
  Fail on invalid assets without falling back. Preserve numbered URLs and the moving `latest` aliases.

## Changes and checks

- Prefer the smallest readable change. Look for code to remove before adding a workaround or abstraction.
- Write in plain English and lead with the reader's task. Give each fact one home and link to it.
- For repository Markdown outside `docs/`, check headings and links. For site changes, assemble the
  released guides and run the strict MkDocs build. For assembler changes, also run the unit tests
  in the [contributor checks](CONTRIBUTING.md#check-your-change).
- Get maintainer authorization before merging, publishing release assets, or deploying the site.
