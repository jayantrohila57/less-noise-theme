# Website metrics and privacy

The website displays Microsoft Marketplace installs and Open VSX downloads separately. Open VSX counts successful artifact downloads, not unique installations ([maintainer explanation](https://github.com/eclipse-openvsx/openvsx/issues/1630)). The counters come from the public registry APIs; when an API is unavailable, the page displays a labeled dated snapshot instead. The counts cannot be added as unique users or split by editor.

The website also emits a `lessnoise:install_click` event with a source (marketplace, open_vsx, standalone_vsix) and editor. A click is not a completed install. Site telemetry is **not configured by default**. To enable GA4, set the `less-noise-analytics-id` meta tag to the site's own GA4 Measurement ID. Visitors must opt in using the footer control; Do Not Track and Global Privacy Control are respected. Disabling analytics stops further collection. No analytics IDs are embedded in the extension; the extension remains declarative and has no runtime code.

Registry totals do not reveal individual downloads, installation completion, or editor-specific activity. Historical aggregate totals can be recorded by periodically querying each registry. No download counts are invented.

## Historical snapshots

Run `python3 scripts/registry-stats.py` to retrieve a timestamped JSON snapshot directly from the registries. The **Registry metrics snapshot** GitHub Actions workflow runs daily (or manually), preserving each successful JSON result as a downloadable workflow artifact for up to 90 days. It uses read-only repository permissions and does not change the production site or extension package. Download the artifacts if you need a longer archive. A failed registry request fails the snapshot instead of replacing metrics with zero.
