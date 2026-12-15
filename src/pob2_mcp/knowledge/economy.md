# Price a complete upgrade

PoB2 v0.26.0 models the build. Market evidence must come from the player's
league and time of purchase. These examples use hypothetical amounts.

## Choose the budget before recommending items

- `league_start` means the route must work with drops, vendors and available
  gems. Identify every required dependency. If a unique enables the skill,
  keep the existing skill until the unique is in hand.
- `capped` means one cap across all required purchases. Include replacement
  resistances, required gems and any transition costs. Track prior spending
  across stages. Keep optional luxuries separate.
- `unlimited` removes the spending ceiling. Verify supply, exact rolls,
  requirements and compatibility before proposing the transition.

## Collect evidence

Use [PoE2 trade](https://www.pathofexile.com/trade2) manually. Match the
league, base, required rolls and quantity. Compare several plausible offers.
Save the URL, asking price, denomination, stock and UTC observation time.
A listing can disappear or go unanswered. Confirm the seller can fill the order.

Follow [GGG's developer policy](https://www.pathofexile.com/developer/docs).
The [Currency Exchange](https://www.pathofexile.com/developer/docs/reference#currencyexchange)
provides hourly historical aggregates and excludes the current hour.
[poe.ninja API documentation](https://poe.ninja/docs/api) covers economy data.
Use aggregate trends for context only. Neither source verifies a particular
rare item or an executable price. This server does no live trade scraping.

## Check the basket

Call `check_budget` with mode, purchases, league, currency and a cap for
capped mode. Each purchase needs name, positive integer quantity, nonnegative
unit_price, source, league, currency and observed_at in UTC. Use the same
league and currency throughout. The 24-hour freshness window includes exactly
24 hours and excludes future observations. Refresh stale or missing quotes
and re-price mixed currencies before claiming affordability. Preserve unknown
costs alongside the known subtotal.

Example with a cap of 10 Exalted Orbs and no prior spending. A bow at 6
plus two rings at 2 each totals 10. If the second ring costs 3, the total
is 11. Keep the old bow and look for one at 5 or less. If the second ring
has no quote, the known subtotal is 8 and affordability remains unknown.
If the player already spent 3, only 7 remains for this stage. Recheck the
complete basket before buying the first piece.
