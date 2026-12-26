# Records of Eminence: next tasks (2026-12-25)

Record results in the Toolkit at `/domains/roe`.

## Where things stand

Passed in game (owner): the four starter guides, the objective menu basics, sparks rewards, a single shop purchase, the Reclaimer in all three cities, the Teleports by Twilight offer and accept, and both monthly deed objectives (Experience Chains, Chocobo Races). The menu showed 2056 sparks and 30 deeds of heroism.

The server code is on the DSP branch `feature/records-of-eminence` (commit `0b31cc2b0a`), which is not pushed or merged. The test server runs that commit.

The test server's normal monster level cap is turned off (`NORMAL_MOB_MAX_LEVEL_RANGE_MIN` and `MAX` set to 0 in `scripts/globals/settings.lua`, previously 81 and 84). This is a local, uncommitted setting and affects every zone.

## Test next

1. **A.M.A.N. Validator** (`validator-rewards`): there are now deeds to spend. Check the menu, a claim, that it cannot be claimed twice, key item and redeem, then the other cities.
2. **Teleports by Twilight** (`tbt-points`, `tbt-finish`): visit the six telepoints and turn in.
3. **Shifty Shades of Prey onward** (`shifty`, `petals`, `mocking`): start after Teleports by Twilight.
4. **Shop** (`shop-open`, `shop-buy`): 2056 sparks allow stacks, books, ammunition, not enough sparks, full inventory, rare item and weekly limit.
5. **Menu and rewards** (`menu`, `rewards`): categories, drop, the 30 objective limit, persistence across zoning and relog, first-time versus repeat sparks.
6. **Monthly objectives** (`monthly-deeds`): confirm neither pays twice in the same month.
7. **Monthly reset** (`monthly-deeds`, step `reset`): only testable after the month changes, or with a controlled change on the test database.

## Develop next

1. **Timed, daily and weekly objectives** are not built (`not-covered`).
2. **More objective triggers** (crafting, gathering, missions, quests, job levels) and objectives that need mob names or families.
3. **Unity objectives and accolades.**
4. **Validator rewards whose items are missing** from the server item table: decide whether to import them and verify each against the client.
5. **Branch and merge**: push `feature/records-of-eminence` and merge it once the tests above are acceptable.
