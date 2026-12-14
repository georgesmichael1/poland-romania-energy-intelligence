# Poland and Romania: whether an early-to-mid development renewables IPP should enter, when, or not at all

Built for an IPP that works early to mid development in solar, wind or storage. First pass compiled on 14 December 2026. Every figure carries its publisher, its URL and the date it was checked.

## How it is organised

- `facts.json`: one row per published figure. Metric, value, unit, period, publisher, URL, check date. Where the publisher states a range or a phrase rather than a single number, the phrase sits in `value` and `unit` is left blank. No row is our own sum, estimate or projection.
- `news.json`: what happened, in our words, with publisher, URL and one line on why it changes the entry read.
- `routes.json`: the revenue routes open to a new project in each country, what each pays, and where it stands today.
- `tests.json`: the four tests that decide entry, answered for both countries.
- `breakers.json`: what would break the read, with the evidence behind each.
- `index.html`: the dashboard. It reads the JSON files, so it updates as the store grows.
- `build_store.py` and `make_workbook.py`: the generators. `poland-romania-energy.xlsx` is the Excel copy, one sheet per country plus Compare, Routes, News, Cautions and Sources.

## The read

### Poland: enter now, but not as a solar merchant

Poland is the market where the entry ticket is cheap. The grid act in force since 30 April 2026 released more than 80 GW of connection capacity in six months, cut application processing by a third, and let 233 connection conditions lapse for unpaid deposits (25.5 GW of storage, 12 GW of PV, 15.4 GW of wind). The deposit is PLN 30/kW for the first 100 MW. Connection conditions are valid for one year.

What changed is the product. Solar's value factor is 0.60 and 21% of solar output fell in negative-price hours in the 12 months to November 2026; 1,426.7 GWh was curtailed in January to July 2026, 5.08% of available energy, and only 4.1 GWh of that was network-constrained. Onshore wind earns 0.94 of baseload. The 2026 auctions cleared solar at PLN 180-327.77/MWh against a PLN 389 reference, close to or below the assessed solar capture of EUR 63.5/MWh, so the auction is a hedge rather than a premium. Poland has 83 corporate PPAs and was the third-largest PPA market in Europe in 2025.

The capacity market still pays (PLN 465.02/kW-yr for 2030 delivery) but batteries were de-rated to 13.39%, so a battery sells about a seventh of its megawatts into the auction. A two-hour Polish battery earned EUR 442k/MW/yr in the year to September 2026, 92% of it from balancing services against a 1.8 GW reserve market, and Modo's central case has that falling 63% by mid-2028.

### Romania: not greenfield, and not on this year's spot

The connection is the scarce asset and it is now priced. The first capacity allocation auction ran from 30 October to 12 November 2026 and offered zero MW for 2028-2031 in all ten zones, then 1,566 MW from 2032 to 2037 at starting prices of EUR 136,000-719,000/MW, with a EUR 20,000/MW participation guarantee and a connection guarantee raised from 5% to 20% of the tariff.

The CfD, the route that made Romanian solar bankable, is nearly exhausted: about 740 MW of state-aid quota remains after three rounds and no fourth round is in the OPCOM register. Its strikes sit at the forward capture price (round II solar averaged EUR 40.46/MWh against a 10-year capture assessment of EUR 40.4/MWh), so the contract hedges rather than pays. It also does not pay for energy shifted into storage, which is why the storage money moved to a separate stand-alone call: EUR 150m, oversubscribed 13.4 times.

The spot market is hot (2026 averaged EUR 155/MWh, November PZU RON 1,382/MWh, EUR 411/MWh on 10 November) but that is a scarcity signal, not an entry case, because the same market offers no connection before 2032.

### When

Poland through 2027: originate or buy early-stage wind and solar-plus-storage, take the connection while conditions are being reissued, and build against a corporate PPA. Romania is a 2027 decision, after the first grid auction clearing prices and the February 2027 application window; the trigger is a portfolio with signed connection contracts and commissioning before 2032 at a price that leaves the forward capture case intact.

## What is not settled

- Romanian curtailment is not in this store. The grid reform only took effect in 2026 and published series are short; it is the next gap to close.
- Polish ready-to-build valuations are from H2 2024 (buyers EUR 52,800-97,800/MWp, sellers EUR 113,800-204,040/MWp). A 2026 benchmark would sharpen the exit, not change whether it exists.
- The 12-month establishment-authorisation deadline in Romania could return capacity to the market before 2032 if legacy ATR holders fail to comply. That is a hypothesis, not a published outcome, and the single most valuable thing to watch in 2027.
- Neither country's 2027 auction calendar is published.
- This is an entry read, not a financial model. No project revenue, capex or return is calculated here.
