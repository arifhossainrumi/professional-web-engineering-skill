# 24 · Performance, discovery and operational budgets
Sources [LH] [VITALS] [SEARCH] [MOVE] [WAF] [SRE]. Combine with 11–13. Use Performance experiments for latency or capacity, Large catalogs for search and Infrastructure for capacity or recovery.

## Performance experiments
Pin lab version, URL set, CPU, network, locale, cache and dataset. In Lighthouse CI collect repeated runs against an isolated local production build. Example local configuration fragment for a reviewed fixture:
~~~json
{"ci":{"collect":{"url":["http://127.0.0.1:3000/"],"numberOfRuns":5},"assert":{"assertions":{"largest-contentful-paint":["error",{"maxNumericValue":2500,"aggregationMethod":"median"}]}},"upload":{"target":"filesystem","outputDir":"./private-lhci"}}}
~~~
Run collect and assert with the pinned CLI. Keep private output outside tracked files. Compare route-level compressed JS, shared chunks, hydration CPU and long tasks to the same base. Use 18 for numeric CI limits. Allocate a response budget across queue, app, query and downstream waits. Trace critical path under load and monitor end-to-end percentiles separately. Check plans, lock waits, pool saturation and rows examined.

On a low-end phone profile representative input, navigation and scrolling. Repeat mount/unmount and inspect retained DOM, listeners, timers, textures and heap after collection. For field RUM sample permitted events with coarse route, device and release only. Avoid IDs and raw URLs. Compare p75, sample mix, errors and conversion across equivalent windows after rollout. For high INP inspect input delay, handler and presentation separately. Test removal or deferral of a suspected tag on a controlled build and verify field recovery.

## Large catalogs and migrations
Inventory indexable categories, product variants, pagination and locale relationships. Allow curated facets with distinct value and stable URLs. Bound crawlable combinations and avoid infinite sort links. Use canonical only for substantially equivalent content. Check direct fetch, rendered JS and links without scrolling. Compare response status, metadata, structured data and visible inventory. Preserve discontinued item guidance where useful.
Map old URL → closest equivalent or deliberate removal. Verify permanent redirects in one hop, avoid loops and unrelated defaults. Update internal links, alternates, canonicals and sitemaps. Sample top traffic, long tail and malformed URLs. After authorized release compare Search Console coverage, query clicks, crawl errors and indexing against migration cohorts. Investigate drops by template and region before changing redirects.

## Infrastructure and recovery
Keep infrastructure as code reviewed and versioned. Separate environments and restricted state, pin providers, validate plans, flag destructive replacements, review drift and rehearse reversal. Estimate unit cost per successful journey including compute, storage, logs, egress and idle replicas. Alert on trend and budget with an owner. Choose multi-region only when locality or recovery goals justify cost and complexity. Specify writer authority, replication lag, conflicts, routing, residency and failback.
Rehearse regional loss in an isolated environment with external effects disabled. Fence old writer, verify replica checkpoint, exercise dependency failover and smoke critical reads and writes. Measure actual loss and recovery against 13, reconcile delayed jobs, verify failback without dual writers and file corrective actions.
