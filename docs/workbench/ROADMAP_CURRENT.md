# Mission Toolkit — current roadmap

**Status refreshed 2026-12-03.** An **open/draft** PR is not merged functionality.

**Owner direction — 2026-12-03:** housekeeping only. The next development campaign is functional individual job brains in XiHeadless-DSP before configurable job options, personalities or advanced fleet simulation. No implementation, gameplay, deployment or new content production is authorized here. Toolkit product requirements remain open but are not active assignments.

Pinned pre-recovery main: `8b6076733190a542bef3d9cac98cd70423500ee9`. [Previous October roadmap](https://github.com/sarthax/FFXI-Mission-Toolkit/blob/8b6076733190a542bef3d9cac98cd70423500ee9/docs/workbench/ROADMAP_CURRENT.md), [archived roadmap](archive/ROADMAP_CURRENT_PRE_COORDINATOR_RETIREMENT_20261027.md), [implementation ledger](ROADMAP.md) and [audit status](AUDIT_STATUS.md) retain evidence and detailed historical context. The A–E coordinator (#1348/#1398) is retired; no wave dispatch, claim rituals or old ready labels constitute authority.

## Recently reconciled backlog — recovery disposition

- [#1221](https://github.com/sarthax/FFXI-Mission-Toolkit/issues/1221) is the consolidated exact-ref cleanup tracker: all 29 pre-recovery refs compared, four non-main ancestor tips, 24 diverged tips. #511 closed after confirming all its named superseded refs absent. Do not delete without local worktree, protection, dependency and patch-equivalence/supersession checks. All 23 ordinary diverged branches differ on at least one changed path; the WIP database/log branch was intentionally excluded from that comparison and requires separate preservation/privacy review.
- Seven obsolete dispatch-only tickets (#1345/#1346/#1354/#1355/#1360/#1371/#1375) closed as retired assignments, not proof of product acceptance. Genuine technical follow-ups stay under their product issues.
- #1450 and #1314 are merged. #1484 and #1405 are closed; #1485 closed unmerged. Run options are not automatically certified by issue closure; reconcile actual current source/guards when the operator workflow is selected.
- #1338 personality catalog expansion, #1340 advanced fleet UI and #1178 autonomous worker dispatch are parked; preserve existing implementation and research. Headless #631 tracks job-brain functionality. Headless #519 is the corresponding docs-only recovery roadmap.

## Product outcomes — actual work still open (preserved, no current development assignment)

Priority labels are those recorded on 2026-10-28. They are not assignments.

| Priority | Outcome | Existing tracker | Evidence and next gate |
|---|---|---|---|
| **P0** | Safe operator workflow | #1333 | #1336/#1341 sandbox guards and #1493 supervisor authentication ordering merged. Preserve actual local/browser isolation, dirty-draft and readiness gates. |
| **P0** | Readable run results and provenance | #1408/#1428/#1419, parent #1406 | #1420 merged as evidence handoff, not independent gameplay proof; #1422/#1426 closed unmerged; standalone prototype issues #1421/#1425 closed as superseded (not product acceptance). #1498 records historical MOG-09 findings. Preserve readable expected vs observed steps, runner/lifecycle/oracle separation, UNKNOWN and exact evidence identity. |
| **P1** | No-code authoring and versioned test catalog | #1406/#1407/#1410/#1412 | #1500 plain-language labels and templates, #1503 Quick Setup, #1505 navigation merged. #1411 scoped editor work closed. No complete non-developer workflow acceptance established. |
| **P1** | Headless execution/evidence integration | #1197/#1202, Headless #110/#112/#47 | Toolkit #1487 and Headless #566 merged synthetic fixture/manifest work; exact current-head producer/consumer testing remains a gate. #1502 Phase A durable offline receipt store merged; UNKNOWN and no v1 importer eligibility retained, Phase B blocked on execution binding. No independent gameplay PASS from fixture identity or offline receipts. |
| **Ongoing** | Other product capabilities | Existing open issues | Feature/Behavior Trace, capture analysis, catalog/readback, migrations, Auction House and server administration remain preserved. Select specific reproducible problems only after owner direction. |

## Working and review rules

One owner-directed bounded slice, isolated branch/worktree, focused PR, local-first tests, exact-head acceptance and explicit owner merge approval. Preserve actual findings, failed/skipped/NOT_RUN tests and privacy-safe engineering receipts. Avoid deliberate hosted Actions dispatch/reruns. No automatic branch deletion, mass issue closure, revived agent dispatch, duplicated game executor or implicit live authorization. Keep Toolkit user-facing authoring/evidence distinct from Headless execution and job brains. Use disposable test characters and authorized environments only after separate approval.

Historical release evidence does not carry forward to a different commit, browser session or server revision. Preserve UNKNOWN, BLOCKED and NOT_RUN. Protect credentials, user identities, raw captures, databases and test-account details.

## Recovery continuation — 2026-12-03

Detailed exact-tip evidence remains in #1221 ([identity/readiness and rehearsal crosswalk](https://github.com/sarthax/FFXI-Mission-Toolkit/issues/1221#issuecomment-7397978432), [Results v2 crosswalk](https://github.com/sarthax/FFXI-Mission-Toolkit/issues/1221#issuecomment-7398259788)). #1284 and #1342 superseded by reachable #1287/#1445; #1350 is test-only rehearsal. #1413/#1418/#1417/#1422/#1426 have documented supersession through #1464/#1465/#1467/#1488 on main; no claim of exact historical test parity or product acceptance.

- `feature/evidence-to-scenario-draft` at `8a26ce02d899407c77b47a16c9a8b860424aa8a6`: #1271 merged to main (result `27ba363ad5f3420e29f8c7886ce5057ef2d71f63` reachable); #1276 extends reviewer replay. Current main contains scenario_review_workflow.py and the offline reviewer handoff documentation. SUPERSESSION-EVIDENCE, not full patch equivalence.
- `feature/chocobo-p0-results` at `d20a334b4368f80838ec13f15cb8708e93bf858b`: PRESERVE-UNINTEGRATED-CANDIDATE. Exact compare against #1401 original head `d87598d7841816c86a232110ffbbc911d0e4fd59` is 22 ahead / 0 behind across four paths (readiness catalog, scenario inventory, GM command catalog and live harness). Current main lacks CHO-L30/whistle_ride in the checked scenario inventory and harness. Historical branch reports duration/subpower observations via temporary probe, speed byte not read back; evidence arrays empty. No independent gameplay acceptance or safe replay established. Retain entire branch for later scoped Chocobo evidence/implementation audit; no server operations or automatic merge.
- Local preservation and retirement review are recorded in the checkpoint below. Cleanup remains HOLD. Existing product issues stay open where acceptance is unresolved.

## Local recovery checkpoint — 2026-12-03

Operator-reported BASELINE-PREP-1, PRESERVE-1, ENV-BASELINE-1 and FOUNDATION-PREP-1 summaries establish clean independent Toolkit and Headless clones and verified recovery of 16 unpublished commits across both projects; the independent local storage backup is verified. FOUNDATION-PREP-1R remains incomplete. Detailed protected reports and data stay local. Third-copy result and test-isolation closeout remain pending.

The 170 candidate refs across both repos (166 Headless, four Toolkit) and 53 UNKNOWN are review dispositions only. No branch removal, stale-clone synchronization, historical worktree removal or cleanup approved. Preserve the WIP/database/log and Chocobo branches. Large active zone database, database backups, mission reports, visualization, language data, research data and credential-class files remain retained; determine recoverability and consistent snapshot requirements before any authorized data copy or cleanup. No database query, service stop or data transfer authorized here.

Toolkit backlog remains preserved and inactive during the Headless functional job campaign. The isolated Headless offline baseline is BLOCKED/NOT_RUN; registration and additive combat outcome designs await scope approval and baseline reconciliation. Do not infer Toolkit acceptance from the Headless restore or historical evidence. Current-head cross-project conformance (#1197/#1202; Headless #110/#112/#47) remains pending. No source changes, implementation, merge, gameplay, deployment or hosted Actions authorized by this update.
