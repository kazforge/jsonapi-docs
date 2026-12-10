# Publishing

Core and Spring publish their guides with their own software releases. The portal builds those guides; it does not edit or republish the release assets.

## Publish a revision

Keep the original `docs-site.tar.gz` (revision 0). Append `docs-site-r1.tar.gz`, `docs-site-r2.tar.gz` and so on to the same release. The portal uses the highest numeric revision without changing URLs or version pickers. A `docs-release-published` dispatch runs the strict MkDocs build and Pages deployment. No new software release or portal PR is needed.

Never replace an asset. To roll back, review a docs revert and publish it as the next revision.

## Asset checks

Each archive needs the label `docs-source-sha=<40 lowercase hex characters>;software-tag-sha=<40 lowercase hex characters>`. The software SHA must match the release tag's commit. The docs commit must descend from that tag and be reachable from the product's default branch. Each revision must also descend from the original docs commit. The product owns review for docs-only scope and compatibility with the released API; ancestry does not prove either.

Missing originals, duplicate revisions or source SHAs, malformed asset names, and invalid labels or provenance fail the build, even for historical releases. The assembler does not fall back to an older asset. It downloads by verified asset ID and checks the SHA-256 digest when GitHub supplies one.

## Navigation

An archive supplies a `nav.yml` list beginning with `index.md`, optionally with a label. The original Core 0.4.0 asset can use the [legacy manifest](docs/core/nav.yml); the original Spring 0.1.0 asset can use file ordering. Revisions must supply their own manifest. The portal does not derive navigation from product Markdown or discovery files.

### Latest documentation URLs

The portal also assembles `/core/latest/` and `/spring/latest/` from the latest verified release archives. These are moving documentation URLs; use a numbered version when linking to an exact release. The sitemap lists the portal and product entry pages and the latest guides only. The identical current numbered snapshot points to its latest counterpart via canonical metadata; historical snapshots remain accessible with their own canonical URLs. No release assets are modified.
