#!/usr/bin/env python3
# Builds the Poland / Romania store. One row per published figure; no row is our own sum.
import json, os, datetime

OUT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "2026-12-14"
UPDATED = "2026-12-14T08:20:00+02:00"

S = {
 "ure-cm2030": ("Energy Regulatory Office (URE)", "https://www.ure.gov.pl/en/communication/news/504,The-President-of-URE-announces-the-final-results-of-the-main-capacity-market-auc.html"),
 "ess-cm2030": ("Energy Storage News (pv magazine)", "https://www.ess-news.com/2025/12/30/poland-downgrades-bess-availability-plummets-total-awards-in-capacity-market-auction/"),
 "ure-auctions2025": ("Energy Regulatory Office (URE)", "https://www.ure.gov.pl/en/communication/news/449,2025-RES-Auctions-Solar-tops-wind-again.html"),
 "pse-uc84": ("PSE (Polish TSO)", "https://www.pse.pl/biuro-prasowe/aktualnosci/-/asset_publisher/fwWgbbtxcZUt/content/ustawa-sieciowa-przynosi-efekty-pse-podsumowuja-pol-roku-dzialania-uc84"),
 "modo-pl": ("Modo Energy", "https://modoenergy.com/research/en/poland-bess-market-outlook-2026-reserves-revenue-grid-reform"),
 "pvm-pl2026": ("pv magazine", "https://www.pv-magazine.com/2026/11/17/poland-awards-1-81-gw-of-solar-in-latest-renewables-auctions/"),
 "wattlas-pl": ("Wattlas (ENTSO-E data)", "https://wattlas.net/capture-price/pl"),
 "argmax-pl": ("argmax.eu", "https://argmax.eu/articles/curtailment-poland-2026/argmax_curtailment-poland-2026.pdf"),
 "kyos": ("KYOS PPA Insights, June 2026", "https://www.kyos.com/app/uploads/2026/06/KYOS-PPA-Report-June-2026-No19.pdf"),
 "thenech-pl": ("TheNech", "https://thenech.com/bess-poland-energy-storage-market/"),
 "wnp-capacity": ("WysokieNapiecie.pl, citing PSE", "https://wysokienapiecie.pl/krotkie-spiecie/pse-moc-farm-wiatrowych-wzros-a-do-12-08-gw-na-1-xi-moc-pv-do-28-46-gw-na-1-x/"),
 "wnp-prices": ("WysokieNapiecie.pl", "https://www.wnp.pl/energia/wzrost-o-43-i-101-proc-ceny-pradu-w-polsce-wystrzelily-co-sie-stalo,1129282.html"),
 "oed-pl": ("Open Energy Data (ENTSO-E day-ahead)", "https://open-energy-data.com/day-ahead?range=2026&zones=PL"),
 "deloitte": ("Deloitte Poland", "https://www.deloitte.com/pl/pl/services/legal/perspectives/reforma-zasad-przylaczania-do-sieci-elektroenergetycznej.html"),
 "baker": ("Baker McKenzie, client alert March 2026", "https://www.bakermckenzie.com/-/media/files/insight/publications/2026/03/polish-versionpoland-grid-act-to-change-res-and-bess-grid-connection-rules.pdf"),
 "efet": ("EFET Foundation (free grid capacity report)", "https://fundacjaefet.pl/en/raport-wolne-moce/"),
 "tamarindo": ("Tamarindo, citing Modo Energy", "https://tamarindo.global/insight/analysis/marketwatch-polands-bess-market-becoming-more-investable-dealmaking-accelerates-2/"),
 "pap-cppa": ("PAP MediaRoom", "https://pap-mediaroom.pl/biznes-i-finanse/siodme-miejsce-polski-w-ue-pod-wzgledem-wolumenu-zawieranych-umow-cppa-oznacza"),
 "pfnexus": ("PF Nexus", "https://www.pfnexus.com/blog/rtb-solar-pv-asset-valuations-cefta-and-eastern-europe-h2-2024"),
 "vz-wind": ("von Zanthier & Dachowski", "https://www.vonzanthier.com/en/2026-three-legislative-projects-shaping-wind-energy-investments-in-poland"),
 "invl": ("Invalda INVL", "https://invaldainvl.com/en/news/invl-renewable-energy-fund-i-signs-agreement-for-the-sale-of-projects-under-development-in-poland/"),
 "pvm-rocfd2": ("pv magazine", "https://www.pv-magazine.com/2025/08/13/romanias-second-renewables-auction-awards-1-4-gw-of-solar-at-average-price-of-e40-46-mwh/"),
 "ariadne-cfd": ("MitOS / Ariadne Labs, CfD guide", "https://ariadnelabs.eu/guides/cfd-auctions-romania.html"),
 "iclg-ro": ("ICLG, Renewable Energy Laws and Regulations 2027: Romania", "https://iclg.com/practice-areas/renewable-energy-laws-and-regulations/romania/"),
 "momentum-grid": ("Momentum Energy", "https://momentumenergy.ro/en/insights/romania-411-eur-spot-zero-grid-capacity/"),
 "auranova": ("Auranova Ventures", "https://www.auranova.io/insights/romania-grid-auction-first-round-2026"),
 "momentum-cfd": ("Momentum Energy", "https://momentumenergy.ro/en/insights/romania-solar-storage-cfd-flaw/"),
 "solarindustry-ro": ("Solar Industry (OPCOM/Transelectrica data)", "https://solarindustry.ro/en/statistics/solar-capture-price-romania"),
 "ec-storage": ("European Commission", "https://ec.europa.eu/commission/presscorner/detail/en/ip_26_524"),
 "ro-storage-call": ("Ministry of Energy (Romania)", "https://energie.gov.ro/wp-content/uploads/2026/08/Anunt-lansare-apel-proiecte-STOCARE-STAND-ALONE_final.pdf"),
 "gov-atr": ("Government of Romania", "https://gov.ro/ro/stiri/avize-tehnice-de-racordare-emise-pentru-80-000-mw-de-aproape-zece-ori-puterea-actuala-necesara-de-energie-a-romaniei"),
 "stg-anre": ("STG Nations Energy", "https://www.stg-nations.com/insights/anre-order-15-2026"),
 "momentum-wind": ("Momentum Energy", "https://momentumenergy.ro/en/insights/romania-cfd-wind-auction/"),
 "roenergy": ("roEnergy, citing Transelectrica", "https://roenergy.info/capacitati-noi-energie-2026-transelectrica/"),
 "enspired": ("enspired trading", "https://www.enspired-trading.com/blog/bess-in-romania"),
 "opcom": ("OPCOM", "https://www.opcom.ro/anunturi-stiri-pp/en/1"),
 "ee-ro": ("EuroEnergy", "https://euroenergy.live/en/prices/romania/2026"),
 "momentum-queue": ("Momentum Energy", "https://momentumenergy.ro/en/insights/romania-31-gw-grid-queue/"),
 "tge-fx": ("TGE monthly report, November 2026", "https://tge.pl/pub/TGE/files/statystyki/raporty_miesieczne/RAPORT_2026_11.pdf"),
}

F = []
def f(id, country, section, metric, value, unit, period, src, note=""):
    name, url = S[src]
    F.append(dict(id=id, country=country, section=section, metric=metric, value=value, unit=unit,
                  period=period, source_name=name, source_url=url, checked=CHECKED, note=note))

# ---------------- POLAND: prices ----------------
f("pl-dam-2026","PL","prices","Day-ahead average, 2026 year to date",133.56,"EUR/MWh","2026 YTD","oed-pl","Aggregator reading ENTSO-E day-ahead prices; 304 negative hours in the period.")
f("pl-nov-spot","PL","prices","Spot average, November 2026","above 1,000","PLN/MWh","Nov 2026","wnp-prices","First month above PLN 1,000/MWh since August 2022; up 43% on October.")
f("pl-dec-peak","PL","prices","Day-ahead peak, early December 2026",1423.20,"PLN/MWh","3 Dec 2026","wnp-prices","Single hour/day price reported by the trade press.")
f("pl-vf-solar","PL","prices","Solar value factor (capture price over baseload), 12 months",0.60,"ratio","to Nov 2026","wattlas-pl","Wind value factor 0.94 over the same window; 21% of solar output fell in negative-price hours.")
f("pl-vf-wind","PL","prices","Wind value factor, 12 months",0.94,"ratio","to Nov 2026","wattlas-pl","")
f("pl-neg-hours","PL","prices","Negative day-ahead hours",303,"hours","1 Jan - 26 Oct 2026","modo-pl","Slightly fewer than the same period of 2025, despite more solar.")
f("pl-curtail-2026","PL","prices","RES curtailed by PSE, January to July",1426.7,"GWh","Jan-Jul 2026","argmax-pl","1,012.6 GWh solar and 414.0 GWh wind; 5.08% of available energy against 3.35% in the same months of 2025.")
f("pl-curtail-network","PL","prices","Share of 2026 curtailment classed as network-constrained",4.1,"GWh","Jan-Jul 2026","argmax-pl","Of 1,427 GWh curtailed, so the constraint is system balance, not transmission.")
f("pl-curtail-value","PL","prices","Revenue lost to curtailment",178,"PLN m","Jan-Jul 2026","argmax-pl","Against PLN 67.4m in the same months of 2025.")
f("pl-pv-cap","PL","prices","Installed solar capacity",28460,"MW","1 Oct 2026","wnp-capacity","PSE figure.")
f("pl-wind-cap","PL","prices","Installed wind capacity",12076,"MW","1 Nov 2026","wnp-capacity","PSE figure.")

# ---------------- POLAND: revenue routes ----------------
f("pl-cm-price","PL","revenue","Capacity market main auction, delivery year 2030: closing price",465.02,"PLN/kW/yr","auction 11 Dec 2025","ure-cm2030","For Polish physical units. Foreign units in the synchronous zone cleared at PLN 78.00/kW/yr.")
f("pl-cm-obligation","PL","revenue","Capacity obligations contracted in the 2030 main auction",6887.64,"MW","delivery 2030","ess-cm2030","Total contracted for 2030 across all auctions: 21.8 GW (URE).")
f("pl-cm-bess","PL","revenue","Capacity obligation won by batteries in the 2030 auction","about 685","MW","delivery 2030","ess-cm2030","Behind that obligation sits roughly 5.1 GW of physical battery capacity, because of the de-rating factor.")
f("pl-cm-kwd-2030","PL","revenue","Storage de-rating factor (KWD), 2030 auction",13.39,"%","delivery 2030","thenech-pl","61.3% for 2029 and 95% for 2027-2028; the same source notes 17-year capacity contracts.")
f("pl-cm-gas","PL","revenue","Gas projects awarded in the 2030 main auction","about 2.4","GW","delivery 2030","ess-cm2030","Reported as the design outcome of the lower battery de-rating.")
f("pl-cm-nomain","PL","revenue","Main capacity auction in 2026","none; quarterly additional auctions for 2028","-","2026","thenech-pl","So a new project's route in 2026-27 is an additional auction, not a main auction.")
f("pl-cm-storage","PL","revenue","Storage holding capacity contracts from the 2028-2030 auctions","about 11","GW","as of Oct 2026","thenech-pl","Compiled from URE results; 172 projects with 3.9 GW also hold NFOŚiGW grants.")
f("pl-bess-installed","PL","revenue","Battery storage in the system",1.3,"GW","1 Oct 2026","thenech-pl","3 GWh of energy; includes home storage, excludes pumped hydro (PSE).")
f("pl-bess-rev","PL","revenue","Revenue of a two-hour Polish battery, benchmark",442,"EUR k/MW/yr","year to Sep 2026","modo-pl","92% from balancing services; PSE buys 1.8 GW of reserve capacity.")
f("pl-bess-rev-fall","PL","revenue","Modelled two-hour battery revenue, mid-2028",165,"EUR k/MW/yr","central case","modo-pl","A 63% fall as batteries compete for a fixed 1.8 GW reserve market.")
f("pl-auction-2026","PL","revenue","2026 RES auctions: solar awarded",1799,"MW","auctions 9-10 Nov 2026","pvm-pl2026","Plus 64 MW onshore wind; 50 winning bids from 22 developers.")
f("pl-auction-2026-price","PL","revenue","2026 RES auction: winning solar prices",180,"PLN/MWh","Nov 2026","pvm-pl2026","Range PLN 180 to 327.77/MWh against a reference price of PLN 389/MWh; small installations cleared PLN 320-377.77 against a PLN 414 reference.")
f("pl-auction-2026-vol","PL","revenue","2026 RES auctions: energy contracted",17.7,"TWh","Nov 2026","pvm-pl2026","About 33% of the volume offered, value above PLN 5.5bn; only two of seven auctions resolved.")
f("pl-auction-2025","PL","revenue","2025 RES auctions: capacity awarded",1.67,"GW","Jul 2025","ure-auctions2025","1.67 GW solar and 82.7 MW wind; PV PLN 216.90-329.68/MWh, wind PLN 100-320/MWh, references PLN 389 and 324.")
f("pl-ppa-pl","PL","revenue","10-year baseload and capture assessment",92.7,"EUR/MWh","2027-2036","kyos","Baseload EUR 92.7; solar capture EUR 63.5 (P25 EUR 50.8); onshore wind capture EUR 80.4 (P25 EUR 64.3).")
f("pl-ppa-count","PL","revenue","Corporate PPAs signed in Poland",83,"contracts","as of Sep 2026","pap-cppa","Poland ranked third in Europe by PPA volume in 2025.")

# ---------------- POLAND: grid and development ----------------
f("pl-grid-released","PL","grid","Connection capacity released under the grid act (UC84), first six months","above 80","GW","30 Apr - 1 Dec 2026","pse-uc84","Application processing time cut by one third; 582 applications in the queue when the law took effect.")
f("pl-grid-lapsed","PL","grid","Connection conditions that lapsed for unpaid statutory deposits",233,"conditions","to 1 Dec 2026","pse-uc84","Covering 25.5 GW of storage, 12 GW of PV and 15.4 GW of wind.")
f("pl-grid-withdrawals","PL","grid","Withdrawals that released further capacity",88,"withdrawals","to 1 Dec 2026","pse-uc84","About 6 GW released.")
f("pl-grid-validity","PL","grid","Validity of connection conditions",1,"year","from Oct 2026","deloitte","Cut from two years; without a signed connection agreement the conditions lapse.")
f("pl-grid-security","PL","grid","Security for the connection agreement",30,"PLN/kW","2026 rules","baker","PLN 30/kW for the first 100 MW and PLN 60/kW above 100 MW.")
f("pl-grid-free","PL","grid","Published free connection capacity in five DSO networks",4501,"MW","2026","efet","Per GPZ station; the transmission operator's own availability list is a separate publication.")
f("pl-queue","PL","grid","Projects holding connection conditions",82.9,"GW","Apr 2026","tamarindo","Against 650 MW under construction and 13 GW with signed agreements at the same date.")
f("pl-storage-plan","PL","grid","Storage in PSE's draft transmission plan",18.2,"GW","2036","thenech-pl","24 GW by 2040; draft plan for 2027-2036.")
f("pl-wind-setback","PL","policy","Minimum distance for onshore wind",700,"m","2026","vz-wind","Unchanged in the 2026 legislative package, which would allow planning and environmental procedures in parallel.")

# ---------------- POLAND: exits ----------------
f("pl-rtb","PL","exit","Ready-to-build solar valuations, buyer and seller expectations","buyers EUR 52,800-97,800/MWp; sellers EUR 113,800-204,040/MWp","-","H2 2024","pfnexus","A dated benchmark; the gap between bid and ask is the point.")
f("pl-invl","PL","exit","Sale of a 33.3 MW Polish solar portfolio",23.7,"EUR m","Mar 2026","invl","Sold by INVL Renewable Energy Fund I to Airengy; the fund says proceeds go to Romanian projects. The mix of operating and development assets in the 33.3 MW is not disclosed.")

# ---------------- ROMANIA: prices ----------------
f("ro-dam-2026","RO","prices","Day-ahead average, 2026",155.31,"EUR/MWh","2026, 345 days","ee-ro","Aggregator reading ENTSO-E day-ahead prices.")
f("ro-nov-pzu","RO","prices","Day-ahead average, November 2026",1382,"RON/MWh","Nov 2026","solarindustry-ro","OPCOM published RON 1,370.67/MWh as the November weighted average; the two figures are a month-to-date and a full-month cut.")
f("ro-oct-pzu","RO","prices","Day-ahead average, October 2026",1265.96,"RON/MWh","Oct 2026","momentum-grid","About EUR 240/MWh; September was RON 917.36/MWh, about EUR 175.")
f("ro-spot-peak","RO","prices","Day-ahead price on 10 November 2026",411,"EUR/MWh","10 Nov 2026","momentum-grid","The week of 2-8 November averaged EUR 293.33/MWh, the highest among the core Southeast European markets.")
f("ro-capture-nov","RO","prices","Solar capture rate, November 2026",94.5,"%","Nov 2026","solarindustry-ro","October 69.8%, September 60.3%, August 70.9%.")
f("ro-ppa-pl","RO","prices","10-year baseload and capture assessment",76.0,"EUR/MWh","2027-2036","kyos","Baseload EUR 76.0; solar capture EUR 40.4 (P25 EUR 32.3); onshore wind capture EUR 75.7 (P25 EUR 60.5).")

# ---------------- ROMANIA: revenue routes ----------------
f("ro-cfd-terms","RO","revenue","CfD contract shape","15 years, two-sided, settled by OPCOM against a reference price","-","in force","ariadne-cfd","Government Decision 318/2024; auctions run by Transelectrica; EUR 3bn from the Modernisation Fund.")
f("ro-cfd-r1","RO","revenue","CfD round I (December 2024)",432,"MW solar","Dec 2024","ariadne-cfd","Solar strikes EUR 45.05-54.18/MWh; wind 1,096 MW at EUR 54.49-77.33/MWh.")
f("ro-cfd-r2","RO","revenue","CfD round II (August 2025): solar",1488,"MW","Aug 2025","pvm-rocfd2","Average EUR 40.46/MWh, range EUR 35.50-45.20, against a EUR 73/MWh ceiling. The OPCOM register shows a slightly different range, EUR 36.69-45.98; the two publications disagree and both are kept.")
f("ro-cfd-r2w","RO","revenue","CfD round II (August 2025): wind",1263,"MW","Aug 2025","ariadne-cfd","Strikes EUR 65.17-79.50/MWh, average about EUR 73.80.")
f("ro-cfd-r3","RO","revenue","CfD round III (December 2025), wind only",9,"contracts","Dec 2025","ariadne-cfd","Strikes EUR 59.95-74.89/MWh.")
f("ro-cfd-none","RO","revenue","Fourth CfD round","none in the register","-","as of 25 Nov 2026","ariadne-cfd","The register lists rounds I to III only.")
f("ro-cfd-quota","RO","revenue","Remaining state-aid quota after three rounds","about 740","MW","Sep 2026","iclg-ro","The ministry's stated remaining quota; no round has been opened against it.")
f("ro-cfd-store","RO","revenue","CfD treatment of stored energy","the scheme does not pay for energy shifted into storage","-","2026","momentum-cfd","So a CfD solar plant has no incentive to charge a battery with its own output.")
f("ro-no-cm","RO","revenue","Capacity remuneration mechanism","none operating","-","2026","enspired","Romania runs an energy-only market; batteries earn merchant and balancing revenue.")
f("ro-bess","RO","revenue","Installed battery capacity",989,"MW","1 Aug 2026","momentum-grid","About 1,000 MW at the end of October; about 2,000 MW expected in 2027 against a 1,200 MW 2030 target.")
f("ro-storage-aid","RO","revenue","State aid for electricity storage approved by the Commission",150,"EUR m","6 Mar 2026","ec-storage","RON 764m scheme.")
f("ro-storage-call","RO","revenue","Stand-alone storage call: oversubscription",13.4,"x budget","6 Nov 2026","momentum-grid","66 applications and 241 drafts requesting RON 10.57bn; aid capped at EUR 69,000/MWh and EUR 15m per company, target at least 2,174 MWh.")

# ---------------- ROMANIA: grid and development ----------------
f("ro-grid-auction","RO","grid","First capacity allocation auction","30 Oct - 12 Nov 2026","-","2026","auranova","Run daily by Transelectrica under ANRE Order 53/2024 as amended by Order 79/2025.")
f("ro-grid-zero","RO","grid","Connection capacity offered for 2028-2031","zero","MW","all ten zones","momentum-grid","Published capacity without new grid works is zero in every zone and every allocation year from 2028 to 2037.")
f("ro-grid-later","RO","grid","Connection capacity offered, 2032-2037","412 MW in 2032; 80 MW in 2035; 862 MW in 2036; 212 MW in 2037","MW","auction Nov 2026","momentum-grid","1,566 MW in total, all of it 2032 or later.")
f("ro-grid-price","RO","grid","Starting price for connection capacity","EUR 136,000-719,000","EUR/MW","Nov 2026","momentum-grid","RON 724,569-3,843,000/MW at the 10 November reference rate.")
f("ro-grid-bond","RO","grid","Participation guarantee for capacity allocation",20000,"EUR/MW","2026","momentum-grid","Introduced by ANRE Order 15/2026; the same order raised the connection guarantee from 5% to 20% of the tariff.")
f("ro-grid-auth","RO","grid","ANRE establishment authorisation deadline","12 months, or the ATR lapses","-","from 25 May 2026","stg-anre","Applies to projects above 1 MW holding connection contracts when the order took effect.")
f("ro-grid-fee","RO","grid","Guarantee for the establishment authorisation",30,"EUR/kW","from 25 May 2026","ariadne-cfd","Applicants already posting a CfD performance bond are exempt.")
f("ro-atr","RO","grid","Grid connection approvals (ATR) issued","about 80,000","MW","Apr 2026","gov-atr","To more than 1,000 holders, over 1,400 approvals; the government's own framing is nearly ten times current need.")
f("ro-pipeline","RO","grid","Storage pipeline by document stage","822 projects, 65.3 GW with ATR","-","1 Aug 2026","momentum-grid","About 25 GW with connection contracts, 12.15 GW with building permits, 3.38 GW with an ANRE establishment authorisation.")
f("ro-queue","RO","grid","Projects holding a valid ATR",1228,"projects","Apr 2025","momentum-queue","About 31 GW; the count is a year old and the reform has changed what a valid ATR is worth.")
f("ro-connected","RO","grid","New generation and storage connected",3414,"MW","Jan-Nov 2026","roenergy","Transelectrica; onshore wind is reported as flat.")
f("ro-res-share","RO","policy","Domestic renewables share of consumption","about 50","%","2026","iclg-ro","Ministry of Energy framing in the ICLG guide.")

facts = dict(meta=dict(updated=UPDATED, checked=CHECKED,
    title="Poland and Romania: whether an early-to-mid development renewables IPP should enter",
    note="One row per published figure, with publisher, URL and check date. No row is our own sum, estimate or projection. Where a publisher states a range or a phrase, the phrase sits in value."),
    facts=F)

# ---------------- NEWS ----------------
N = []
def n(id, date, country, headline, what, why, src):
    name, url = S[src]
    N.append(dict(id=id, date=date, country=country, headline=headline, what=what, why=why,
                  source_name=name, source_url=url, checked=CHECKED))

n("n-pl-cm","2025-12-11","PL","Capacity market 2030 main auction clears at PLN 465.02/kW-yr",
  "198 capacity market units won contracts for delivery in 2030; obligations total 6,887.64 MW and the price for Polish units was PLN 465.02/kW/yr, against PLN 223.77/kW/yr reported for the previous auction.",
  "The price rose because batteries were de-rated to 13.39%, so a battery now sells a seventh of its megawatts into the auction and must earn the rest elsewhere.","ure-cm2030")
n("n-pl-kwd","2025-12-30","PL","Battery de-rating cut to 13.39% for the 2030 auction",
  "Batteries took about 685 MW of obligation, which corresponds to roughly 5.1 GW of physical capacity; gas projects took about 2.4 GW.",
  "The capacity market has stopped being the basis of a battery business case in Poland.","ess-cm2030")
n("n-pl-auction2026","2026-11-16","PL","2026 RES auctions award 1.8 GW of solar at PLN 180-327.77/MWh",
  "Two of seven auctions resolved, contracting 17.7 TWh for more than PLN 5.5bn, about a third of the volume offered; solar prices sat well under the PLN 389/MWh reference.",
  "A CfD in Poland is now priced close to, or below, what solar earns on the market, so the auction is a hedge rather than a premium.","pvm-pl2026")
n("n-pl-grid","2026-12-01","PL","Grid act frees more than 80 GW of connection capacity in six months",
  "PSE reports application processing a third faster, 233 connection conditions lapsed for unpaid deposits (25.5 GW storage, 12 GW PV, 15.4 GW wind) and 88 withdrawals releasing about 6 GW.",
  "The connection, not the land, was the scarce input in Poland; it is being reallocated now, which is a window for a developer with capital.","pse-uc84")
n("n-pl-nov","2026-12-12","PL","Polish spot price above PLN 1,000/MWh in November",
  "The monthly spot average exceeded PLN 1,000/MWh for the first time since August 2022, up 43% on October, with PLN 1,423.20/MWh at the start of December.",
  "Merchant revenue in Poland is high now, which flatters any project case built on today's spot rather than on forward capture.","wnp-prices")
n("n-pl-bessrev","2026-11-05","PL","Polish battery benchmark earns EUR 442k/MW/yr, seen falling 63% by mid-2028",
  "92% of that revenue came from balancing services; PSE buys 1.8 GW of reserve capacity and Modo expects a two-hour battery to earn EUR 165k/MW/yr by mid-2028.",
  "Storage revenue in Poland is a reserve-market rent with a visible ceiling, not a durable arbitrage business yet.","modo-pl")
n("n-ro-cfd2","2025-08-13","RO","Romania's second CfD round awards 2.75 GW",
  "1,488 MW of solar at an average EUR 40.46/MWh (range EUR 35.50-45.20 against a EUR 73 ceiling) and 1,263 MW of wind at about EUR 73.80/MWh.",
  "Solar cleared at a price close to the forward capture price, so the CfD transferred risk without adding much revenue.","pvm-rocfd2")
n("n-ro-cfd3","2025-12","RO","Third CfD round is wind-only and small",
  "Nine wind contracts at EUR 59.95-74.89/MWh; the ministry's remaining state-aid quota after three rounds is about 740 MW and no fourth round is in the register.",
  "The CfD pipeline in Romania is nearly exhausted, so a new solar project there should be underwritten as merchant.","ariadne-cfd")
n("n-ro-grid","2026-11-13","RO","First grid capacity auction offers nothing before 2032",
  "Capacity offered for 2028-2031 was zero in all ten zones; 1,566 MW was offered from 2032 to 2037 at starting prices of EUR 136,000-719,000/MW, with a EUR 20,000/MW participation guarantee.",
  "In Romania the connection right is the scarce asset and it is now priced. A new entrant pays for it or buys a project that already holds one.","momentum-grid")
n("n-ro-spot","2026-11-13","RO","Romanian spot hits EUR 411/MWh while grid capacity runs out",
  "The day-ahead price reached about EUR 411/MWh on 10 November; the week of 2-8 November averaged EUR 293.33/MWh.",
  "High spot is a scarcity signal, not an entry case: the same market offers no connection before 2032.","momentum-grid")
n("n-ro-reform","2026-05-25","RO","Romania rewrites grid connection: guarantees up, deadlines enforced",
  "ANRE Orders 15/2026 and 16/2026 raised the connection guarantee from 5% to 20% of the tariff, required a EUR 30/kW guarantee for the establishment authorisation, and void ATRs where authorisation is not obtained within 12 months.",
  "Paper positions that used to be cheap to hold now cost money and expire, which may release capacity before the 2032 auction horizon.","stg-anre")
n("n-ro-storage","2026-10-30","RO","Stand-alone storage call oversubscribed 13.4 times",
  "66 applications and 241 drafts requested RON 10.57bn against a EUR 150m scheme; aid is capped at EUR 69,000/MWh and EUR 15m per company, for at least 2,174 MWh.",
  "Romania is paying for storage directly, outside the CfD, which is where the firm-capacity money sits.","momentum-grid")
n("n-pl-invl","2026-03-24","PL","INVL sells its Polish development portfolio and moves capital to Romania",
  "The fund sold 33.3 MW of Polish solar projects to Airengy for EUR 23.7m and said the proceeds would develop its Romanian pipeline.",
  "A development-stage market exists in both countries, and at least one fund prefers Romanian development to Polish today.","invl")
n("n-pl-ppa","2026-09-25","PL","Poland becomes the third-largest PPA market in Europe",
  "83 corporate PPAs had been signed in Poland by September 2026, and 2025 was a record year by volume.",
  "Depth of corporate offtake is what lets a Polish project be built without an auction.","pap-cppa")

news = dict(meta=dict(updated=UPDATED), news=N)

# ---------------- ROUTES ----------------
R = [
 dict(country="PL", route="RES auction (CfD-style, 15-year)", pays="The bid price per MWh, indexed; 2026 solar cleared at PLN 180-327.77 against a PLN 389 reference",
      who="New installations only; auction by technology band", status="Annual; 2026 round ran 9-10 Nov and only two of seven auctions resolved",
      read="Priced at or below forward capture, so it buys certainty, not margin", fact="pl-auction-2026-price"),
 dict(country="PL", route="Capacity market", pays="PLN per kW-year for availability; 2030 delivery cleared at PLN 465.02/kW-yr",
      who="Capacity market units, including foreign units and demand response", status="No main auction in 2026; quarterly additional auctions for 2028",
      read="Still pays gas and demand response; batteries de-rated to 13.39%", fact="pl-cm-kwd-2030"),
 dict(country="PL", route="Merchant and corporate PPA", pays="Day-ahead plus balancing; 10-year solar capture assessed at EUR 63.5/MWh, wind EUR 80.4/MWh",
      who="Any generator; PPA needs a creditworthy offtaker", status="83 corporate PPAs signed; third-largest PPA market in Europe in 2025",
      read="The route that actually finances a Polish project today", fact="pl-ppa-pl"),
 dict(country="PL", route="Balancing and reserve services", pays="PSE reserve contracts; a two-hour battery earned EUR 442k/MW/yr to Sep 2026",
      who="Pre-qualified units", status="PSE buys 1.8 GW of reserve; revenue modelled to fall 63% by mid-2028",
      read="A rent with a hard ceiling, not a growth market", fact="pl-bess-rev"),
 dict(country="RO", route="CfD (two-sided, 15-year)", pays="Strike price; round II solar averaged EUR 40.46/MWh, wind about EUR 73.80/MWh",
      who="New onshore wind and solar through Transelectrica auctions", status="Three rounds done; about 740 MW of quota left; no fourth round in the register",
      read="Priced at forward capture, and it does not pay for stored energy", fact="ro-cfd-r2"),
 dict(country="RO", route="Merchant and PPA", pays="Day-ahead PZU; 2026 averaged EUR 155/MWh but 10-year solar capture is assessed at EUR 40.4/MWh",
      who="Any generator with a connection", status="Deep spot market, thin long-term corporate market by comparison",
      read="The only route left for new solar, and it must be underwritten on forward capture", fact="ro-ppa-pl"),
 dict(country="RO", route="Storage state aid", pays="Capital grant, capped at EUR 69,000/MWh and EUR 15m per company",
      who="Stand-alone storage projects", status="Call closed 30 Oct 2026, 13.4 times oversubscribed",
      read="Where Romania's firm-capacity money is going, and it is not solar", fact="ro-storage-call"),
 dict(country="RO", route="Capacity market", pays="Nothing: no capacity remuneration mechanism operates",
      who="-", status="Energy-only market", read="No fixed payment for firmness; batteries earn merchant and balancing only", fact="ro-no-cm"),
]
routes = dict(meta=dict(updated=UPDATED), routes=R)

# ---------------- TESTS ----------------
T = [
 dict(test="Revenue per MWh", pl="CfD clears at or below forward capture (solar capture EUR 63.5/MWh against auction bids from PLN 180/MWh); wind capture EUR 80.4/MWh against bids up to PLN 320/MWh.",
      ro="Solar CfD strikes EUR 36.69-45.98 against a forward capture of EUR 40.4: the contract is a hedge at fair value, not a premium. Wind capture EUR 75.7 against strikes EUR 59.95-79.50.",
      verdict="Neither market pays a premium for solar. Wind is the better-priced asset in both."),
 dict(test="Connection right", pl="Cheap and being reallocated: PLN 30/kW deposit for the first 100 MW, conditions valid one year, 80+ GW released in six months.",
      ro="Expensive and rationed: zero MW offered before 2032, EUR 136,000-719,000/MW starting prices, EUR 20,000/MW bond, 20% connection guarantee.",
      verdict="Poland's entry ticket is a deposit; Romania's is a capital cost comparable to the asset."),
 dict(test="Development and permitting", pl="Environmental decision first, then building permit; onshore wind held to a 700 m setback; 2026 package would allow parallel planning and environmental steps.",
      ro="ATR, connection contract and ANRE establishment authorisation in a chain, with 12 months to obtain authorisation or lose the ATR; 12.15 GW of storage already holds building permits.",
      verdict="Poland rewards origination; Romania rewards buying an existing position before the authorisation deadline bites."),
 dict(test="Exit and finance", pl="An active RTB market with a wide bid-ask (buyers EUR 52,800-97,800/MWp, sellers EUR 113,800-204,040/MWp in H2 2024); banks finance storage against tolling or floor contracts.",
      ro="Consolidation is running: Renalfa bought CCE's 293 MWp project and GEK Terna bought a solar-plus-storage park; the scarce asset is the connection, so exits are priced off it.",
      verdict="Poland exits on paper quality; Romania exits on the connection right."),
]
tests = dict(meta=dict(updated=UPDATED), tests=T)

# ---------------- BREAKERS ----------------
B = [
 dict(country="PL", risk="Coal leaves the capacity market after 2028 and gas prices fall",
      effect="Wholesale and capture prices could fall just as a 2027-vintage project starts earning; a merchant case built on 2026 spot would not survive it.",
      evidence="Modo Energy central case; Polish day-ahead began tracking gas from April 2026.", fact="pl-ppa-pl"),
 dict(country="PL", risk="Solar capture and curtailment keep deteriorating",
      effect="Value factor 0.60 and 5.08% curtailment with solar compounding at about 17% a year; a solar-only merchant case erodes each year.",
      evidence="Wattlas value factors to Nov 2026; argmax curtailment to Jul 2026.", fact="pl-vf-solar"),
 dict(country="PL", risk="The grid act makes connection abundant",
      effect="If 80 GW of released capacity turns into 80 GW of buildable projects, development margin compresses and RTB prices fall toward buyer expectations.",
      evidence="PSE six-month review, 1 Dec 2026.", fact="pl-grid-released"),
 dict(country="PL", risk="Auction volumes stay small and prices stay low",
      effect="Two of seven auctions resolving and solar clearing at PLN 180-327 means the CfD cannot carry a project on its own.",
      evidence="URE 2025 and 2026 auction results.", fact="pl-auction-2026"),
 dict(country="RO", risk="The connection right costs more than the plant",
      effect="At EUR 136,000-719,000/MW for capacity arriving 2032 or later, the right to connect can exceed the cost of the asset in the most expensive zones.",
      evidence="Transelectrica starting prices, November 2026 auction.", fact="ro-grid-price"),
 dict(country="RO", risk="Forward capture, not spot, is the revenue case",
      effect="Solar capture is assessed at EUR 40.4/MWh over 2027-2036 while 2026 spot averaged EUR 155; a case built on spot overstates revenue several times over.",
      evidence="KYOS June 2026 assessment against OPCOM 2026 averages.", fact="ro-ppa-pl"),
 dict(country="RO", risk="No CfD headroom and no fourth round",
      effect="About 740 MW of quota remains and no round is scheduled, so new solar is merchant-only.",
      evidence="ICLG Romania 2027; OPCOM register as of 25 Nov 2026.", fact="ro-cfd-quota"),
 dict(country="RO", risk="The 12-month authorisation cliff frees capacity before 2032",
      effect="If legacy ATR holders miss the establishment-authorisation deadline, capacity may return to the market earlier than the auction calendar implies. This is a hypothesis to test, not a published fact.",
      evidence="ANRE Order 15/2026 and the 12-month rule.", fact="ro-grid-auth"),
]
breakers = dict(meta=dict(updated=UPDATED), breakers=B)

def w(name, obj):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=1)
    print(name, len(obj.get("facts", obj.get("news", obj.get("routes", obj.get("tests", obj.get("breakers", [])))))))

w("facts.json", facts)
w("news.json", news)
w("routes.json", routes)
w("tests.json", tests)
w("breakers.json", breakers)
