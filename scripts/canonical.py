"""Prefer the durable latest URL for the identical current release snapshot."""

from urllib.parse import urljoin


def on_page_context(context, page, config, nav):
    parts = page.url.split("/", 2)
    if len(parts) == 3 and config.extra["latest_versions"].get(parts[0]) == parts[1]:
        page.canonical_url = urljoin(config.site_url, f"{parts[0]}/latest/{parts[2]}")
    return context
