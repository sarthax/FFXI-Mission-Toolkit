# Mission Toolkit — current roadmap

**Owner direction — 2026-12-03:** housekeeping only. The next development campaign is functional individual job brains in XiHeadless-DSP before configurable job options, personalities or advanced fleet simulation. No implementation, gameplay, deployment or new content production is authorized here. Toolkit product requirements remain open but are not active assignments.

Pinned pre-recovery main: `8b6076733190a542bef3d9cac98cd70423500ee9`. [Previous October roadmap](https://github.com/sarthax/FFXI-Mission-Toolkit/blob/8b6076733190a542bef3d9cac98cd70423500ee9/docs/workbench/ROADMAP_CURRENT.md), [archived roadmap](archive/ROADMAP_CURRENT_PRE_COORDINATOR_RETIREMENT_20261027.md), [implementation ledger](ROADMAP.md) and [audit status](AUDIT_STATUS.md) retain evidence and detailed historical context. The A–E coordinator (#1348/#1398) is retired; no wave dispatch, claim rituals or old ready labels constitute authority.

## Recovery disposition

- [#1221](https://github.com/sarthax/FFXI-Mission-Toolkit/issues/1221) is the consolidated exact-ref cleanup tracker: all 29 pre-recovery refs compared, four non-main ancestor tips, 24 diverged tips. #511 closed after confirming all its named superseded refs absent. Do not delete without local worktree, protection, dependency and patch-equivalence/supersession checks. All 23 ordinary diverged branches differ on at least one changed path; the WIP database/log branch was intentionally excluded from that comparison and requires separate preservation/privacy review.
- Seven obsolete dispatch-only tickets (#1345/#1346/#1354/#1355/#1360/#1371/#1375) closed as retired assignments, not proof of product acceptance. Genuine technical follow-ups stay under their product issues.
- #1450 and #1314 are merged. #1484 and #1405 are closed; #1485 closed unmerged. Run options are not automatically certified by issue closure; reconcile actual current source/guards when the operator workflow is selected.
- #1338 personality catalog expansion, #1340 advanced fleet UI and #1178 autonomous worker dispatch are parked; preserve existing implementation and research. Headless #631 tracks job-brain functionality. Headless #519 is the corresponding docs-only recovery roadmap.

## Product backlog (preserved, no current development assignment)

| Outcome | Existing tracker | Evidence and next gate |
|---|---|---|
| Safe operator workflow | #1333 | #1336/#1341 sandbox guards and #1493 supervisor authentication ordering merged. Preserve actual local/browser isolation, dirty-draft and readiness gates. |
| Readable run results and provenance | #1408/#1428/#1419/#1421/#1425, parent #1406 | #1420 merged as evidence handoff, not independent gameplay proof; #1422/#1426 closed unmerged. #1498 records historical MOG-09 findings. Preserve readable expected vs observed steps, runner/lifecycle/oracle separation, UNKNOWN and exact evidence identity. |
| No-code authoring and versioned test catalog | #1406/#1407/#1410/#1412 | #1500 plain-language labels and templates, #1503 Quick Setup, #1505 navigation merged. #1411 scoped editor work closed. No complete non-developer workflow acceptance established. |
| Headless execution/evidence integration | #1197/#1202, Headless #110/#112/#47 | Toolkit #1487 and Headless #566 merged synthetic fixture/manifest work; exact current-head producer/consumer testing remains a gate. #1502 Phase A durable offline receipt store merged; UNKNOWN and no v1 importer eligibility retained, Phase B blocked on execution binding. No independent gameplay PASS from fixture identity or offline receipts. |
| Other product capabilities | Existing open issues | Feature/Behavior Trace, capture analysis, catalog/readback, migrations, Auction House and server administration remain preserved. Select specific reproducible problems only after owner direction. |

## Working and review rules

One owner-directed bounded slice, isolated branch/worktree, focused PR, local-first tests, exact-head acceptance and explicit owner merge approval. Preserve actual findings, failed/skipped/NOT_RUN tests and privacy-safe engineering receipts. Avoid deliberate hosted Actions dispatch/reruns. No automatic branch deletion, mass issue closure, revived agent dispatch, duplicated game executor or implicit live authorization. Keep Toolkit user-facing authoring/evidence distinct from Headless execution and job brains. Use disposable test characters and authorized environments only after separate approval.

Historical release evidence does not carry forward to a different commit, browser session or server revision. Preserve UNKNOWN, BLOCKED and NOT_RUN. Protect credentials, user identities, raw captures, databases and test-account details.
