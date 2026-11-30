#!/usr/bin/env python3
"""Build r0/datasets/adproduct/1.0.json, the r0 ad product verticals.

The verticals (code, name, description, keywords) and the rules that place
every IAB Ad Product code on one vertical live in this file. A rule key is an
IAB id, or "parent/id" when the id is not unique. The rule nearest to a node
on its ancestor chain wins, so a subtree follows its root unless a child is
listed separately.

usage: python3 -I r0/datasets/adproduct/build.py [repo root]
Then run `make gen-r0` to regenerate the Go dictionaries.
"""
import json
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.normpath(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))

# IAB Ad Product 2.0 (cattax 8) subtree -> vertical.
AP20 = {
    "1000": "rsk", "1001": "adl", "1002": "alc", "1008": "evt",
    "1010": "biz", "1016": "job", "1017": "sof", "1026": "tel", "1027": "sof",
    "1049": "can", "1058": "fas", "1075": "ecm", "1082": "sof", "1088": "bea",
    "1097": "tec", "1098": "vid", "1103": "sof", "1120": "vid", "1121": "vid", "1122": "vid",
    "1123": "ecm", "1124": "fam", "1128": "hom", "1131": "fod", "1138": "bea",
    "1145": "hom", "1148": "hom", "1152": "bea", "1155": "fod", "1165": "fod",
    "1178": "bea", "1179": "bea", "1188": "fod", "1189": "hom", "1192": "fas",
    "1196": "hom", "1201": "fod", "1208": "phr", "1209": "hom", "1214": "bea",
    "1215": "bea", "1221": "hom", "1224": "pet", "1229": "fod", "1239": "rel",
    "1240": "bea", "1244": "bea", "1248": "fam", "1253": "nut", "1256": "hom",
    "1259": "dat", "1262": "rsk",
    "1263": "hom", "1264": "tec", "1271": "bea", "1290": "fas",
    "1291": "nut",
    "1295": "edu", "1301": "job", "1309": "swp", "1310": "job", "1311": "job",
    "1315": "evt", "1316": "ecm",
    "1328": "fam",
    "1335": "bnk", "1338": "lon", "1340": "ins", "1347": "ins", "1348": "lon",
    "1349": "lon", "1350": "inv", "1351": "inv", "1352": "inv", "1353": "lon",
    "1355": "fod",
    "1361": "gam", "1363": "swp", "1364": "swp", "1366": "bet", "1367": "bet",
    "1368": "hom", "1371": "ecm",
    "1378": "med", "1386": "phr",
    "1396": "hom", "1416": "leg",
    "1419": "ent", "1423": "vid", "1425": "vid", "1435": "bet", "1438": "sof",
    "1443": "inv", "1448": "cry",
    "1452": "npo", "1459": "edu",
    "1460": "pet", "1467": "tel", "1473": "phr", "1474": "pol", "1482": "rea",
    "1487": "rel",
    "1494": "ecm", "1496": "tec", "1497": "fas", "1501": "fod", "1502": "hom",
    "1505": "pet", "1508": "spo", "1509": "evt",
    "1510": "spo",
    "1519": "med", "1520": "phr", "1521": "phr", "1523": "nut",
    "1524": "spo", "1529": "tra", "1544": "tob", "1551": "veh", "1576": "wpn",
}

# IAB Ad Product 1.0 and 1.1 (cattax 3) subtree -> vertical.
AP10 = {
    "1": "sof", "2": "veh", "3": "ent", "4": "biz", "5": "edu", "6": "ent",
    "7": "bnk", "8": "fod", "9": "vid", "0": "spo", "11": "ent",
    "12": "ent", "13": "med", "14": "ent", "15": "tra", "16": "ent", "21": "ecm",
    "22": "ent", "23": "spo", "24": "tra",
    "27": "ent", "29": "evt", "30": "evt", "47": "bet", "27/51": "evt",
    "53": "veh", "100": "veh", "109": "veh",
    "113": "bea",
    "119": "biz", "121": "ecm", "129": "pol", "130": "job", "139": "pol",
    "147": "ecm", "148": "tec", "150": "fod", "159": "tel",
    "167": "fas", "183": "ecm",
    "190": "tec", "191": "vid", "208": "tel", "218": "vid", "219": "vid",
    "220": "ecm", "221": "fod", "428": "bea", "467": "ecm", "468": "veh",
    "472": "hom", "475": "hom", "478": "tec", "482": "hom", "486": "fas",
    "490": "hom", "509": "hom", "511": "hom", "519": "hom", "524": "hom",
    "527": "pet", "532": "hom",
    "535": "hom", "563": "hom", "580": "hom", "592": "rel", "594": "fam",
    "605": "ent", "610": "fam", "615": "fas",
    "616": "edu", "618": "job", "620": "job",
    "625": "fam",
    "631": "bnk", "635": "lon", "637": "ins", "642": "lon", "643": "lon",
    "644": "inv", "645": "inv", "646": "lon",
    "648": "fod", "650": "alc",
    "655": "hom", "668": "ecm", "676": "hom", "677": "biz", "689": "biz",
    "696": "med", "702": "phr", "712": "phr",
    "714": "ecm", "717": "rel", "718": "edu",
    "719": "hom", "736": "leg", "739": "evt", "745": "fam",
    "749": "biz", "752": "npo", "759": "biz", "762": "pet", "768": "phr",
    "769": "rea", "775": "spo",
    "783": "sof", "800": "vid", "801": "cry",
    "802": "spo", "828": "wpn",
    "833": "tra", "859": "ins",
    "860": "sof", "862": "tel",
}

# code, name, description, keywords. Order = id order.
V = [
 ("adl", "Adult Products and Services",
  "Offers for sexually explicit products and services for adults: adult stores, sex toys, adult sites and webcams. Sexual health products and performance pills belong to Nutra and Supplements or Pharmaceuticals.",
  ["adult store", "sex toys", "adult toys", "adult products", "erotic store", "adult webcam", "adult site", "porn site", "xxx site", "adult video on demand"]),
 ("alc", "Alcohol",
  "Alcoholic drinks, their brands, bars and alcohol delivery. Non-alcoholic drinks belong to Food and Beverages.",
  ["beer", "craft beer", "wine", "wine delivery", "whiskey", "vodka", "liquor store", "hard seltzer", "champagne", "cocktail", "alcohol delivery", "brewery"]),
 ("veh", "Automotive and Vehicles",
  "Buying, leasing, renting and servicing vehicles, auto parts, ride-hailing and taxis. Car insurance belongs to Insurance; car loans belong to Loans and Credit.",
  ["car dealer", "new car", "used car", "car lease", "car rental", "test drive", "auto parts", "auto repair", "car wash", "winter tires", "electric vehicle", "motorcycle", "ride sharing", "taxi"]),
 ("bnk", "Banking and Personal Finance",
  "Bank accounts, cards, payments, money transfers, budgeting, accounting and tax filing. Loans belong to Loans and Credit; trading belongs to Investing and Trading; crypto belongs to Crypto and Digital Assets.",
  ["bank account", "checking account", "savings account", "credit card", "debit card", "neobank", "online banking", "money transfer", "payment app", "cashback card", "tax filing", "accounting services", "budget app"]),
 ("bea", "Beauty and Personal Care",
  "Cosmetics, skin and hair care, fragrance, grooming and beauty salon services. Supplements for skin or hair belong to Nutra and Supplements; medical treatments belong to Health and Medical Services.",
  ["makeup", "cosmetics", "skincare", "skin care", "perfume", "fragrance", "shampoo", "anti aging cream", "beauty salon", "hair salon", "nail salon", "hair removal", "tattoo", "razor"]),
 ("biz", "Business Services and B2B",
  "Products and services sold to businesses: marketing, consulting, logistics, industrial equipment, office supplies and small-business services. Business software belongs to Software and Online Services; recruiting belongs to Jobs and Work.",
  ["b2b", "marketing agency", "advertising services", "lead generation", "consulting services", "logistics", "freight", "office supplies", "small business", "industrial equipment", "wholesale", "printing services", "coworking"]),
 ("can", "Cannabis and CBD",
  "Cannabis, THC and CBD products, dispensaries and cannabis equipment, including CBD cosmetics and edibles.",
  ["cannabis", "marijuana", "dispensary", "cbd oil", "cbd gummies", "hemp oil", "thc"]),
 ("tec", "Consumer Electronics",
  "Phones, computers, TVs, cameras, audio, wearables and electronics stores. Video game consoles and games belong to Video Games; phone plans belong to Telecom and Internet.",
  ["smartphone", "iphone", "android phone", "laptop", "gaming laptop", "tablet", "headphones", "earbuds", "smart tv", "television", "camera", "smartwatch", "drone", "gadget", "electronics store"]),
 ("cry", "Crypto and Digital Assets",
  "Cryptocurrency exchanges, wallets, tokens, NFTs and crypto trading. Crypto casinos belong to Gambling and Casino.",
  ["crypto", "bitcoin", "ethereum", "altcoin", "stablecoin", "crypto exchange", "crypto wallet", "crypto trading", "blockchain", "nft", "defi", "token sale"]),
 ("dat", "Dating",
  "Dating apps and sites, matchmaking and casual or serious relationship services. Explicit adult services belong to Adult Products and Services.",
  ["dating", "dating app", "dating site", "online dating", "meet singles", "hookup", "matchmaking", "find a partner", "sugar dating"]),
 ("edu", "Education and Courses",
  "Schools, universities, online courses, language learning, tutoring and certifications. Job search and career services belong to Jobs and Work.",
  ["online course", "university", "college", "degree", "mba", "language learning", "learn english", "tutoring", "bootcamp", "certification", "e-learning", "masterclass", "scholarship"]),
 ("ent", "Entertainment and Media",
  "Video and music streaming, TV, books, audiobooks, podcasts, news media, magazines and social networks. Event tickets belong to Events and Tickets; games belong to Video Games.",
  ["streaming", "movie", "tv series", "music streaming", "video on demand", "podcast", "audiobook", "ebook", "magazine", "newspaper", "anime", "comics", "social network"]),
 ("evt", "Events and Tickets",
  "Concerts, theatre, festivals, exhibitions, museums, theme parks, conferences, celebrations and ticket sales. Sports betting on events belongs to Sports Betting; flights belong to Travel and Tourism.",
  ["tickets", "event tickets", "concert tickets", "movie tickets", "festival", "theme park", "museum", "theater", "theatre", "live show", "comedy show", "conference", "expo", "wedding planning", "zoo tickets"]),
 ("fam", "Family and Kids",
  "Baby and toddler products, toys, parenting, childcare, genealogy and senior living. Children's clothing belongs to Fashion and Apparel; education belongs to Education and Courses.",
  ["baby products", "diapers", "stroller", "baby formula", "toys", "kids toys", "parenting", "childcare", "daycare", "nanny", "family tree", "genealogy", "senior living"]),
 ("fas", "Fashion and Apparel",
  "Clothing, footwear, accessories, jewelry, watches, bags and luggage, and clothing stores. Sportswear sold as sports equipment belongs to Sports and Fitness.",
  ["clothing", "clothes", "fashion", "apparel", "streetwear", "shoes", "sneakers", "dress", "jewelry", "watches", "handbags", "sunglasses", "lingerie", "luggage", "suitcase"]),
 ("fod", "Food and Beverages",
  "Groceries, packaged food, non-alcoholic drinks, restaurants, fast food, meal kits and food delivery. Alcohol belongs to Alcohol; diet products belong to Nutra and Supplements.",
  ["food delivery", "restaurant", "fast food", "takeaway", "pizza", "burger", "sushi", "grocery", "groceries", "meal kit", "coffee", "snacks", "energy drink", "juice", "bakery"]),
 ("gam", "Gambling and Casino",
  "Online and land-based casinos, slots, poker, lottery, bingo and other games of chance, including crypto casinos. Betting on sports and events belongs to Sports Betting; free prize draws belong to Sweepstakes, Surveys and Giveaways.",
  ["casino", "online casino", "live casino", "crypto casino", "casino bonus", "free spins", "slots", "slot machine", "poker", "roulette", "blackjack", "jackpot", "lottery", "lottery tickets", "bingo", "scratch cards"]),
 ("med", "Health and Medical Services",
  "Doctors, clinics, hospitals, dental, vision, mental health, telemedicine and other care services. Medicines belong to Pharmaceuticals; supplements and diet products belong to Nutra and Supplements.",
  ["doctor", "online doctor", "telemedicine", "clinic", "hospital", "dentist", "dental", "therapy", "mental health", "eye exam", "contact lenses", "hearing aids", "physiotherapy", "fertility clinic", "ivf"]),
 ("hom", "Home and Garden",
  "Furniture, home appliances, decor, household goods, tools, gardening, home improvement and home services. Real estate deals belong to Real Estate; home insurance belongs to Insurance.",
  ["furniture", "sofa", "mattress", "home decor", "kitchen", "appliances", "vacuum cleaner", "washing machine", "coffee maker", "air conditioner", "power tools", "garden", "lawn care", "plumber", "home repair", "roofing", "solar panels", "home security", "cleaning services", "pest control", "window replacement"]),
 ("ins", "Insurance",
  "Insurance of every kind: auto, home, life, health, travel and pet, and insurance quotes and apps.",
  ["insurance", "car insurance", "auto insurance", "health insurance", "life insurance", "home insurance", "renters insurance", "travel insurance", "pet insurance", "insurance quote"]),
 ("inv", "Investing and Trading",
  "Stocks, forex, CFDs, brokers, trading platforms, retirement plans and precious metals. Crypto trading belongs to Crypto and Digital Assets.",
  ["investing", "investment", "stocks", "stock trading", "day trading", "trading platform", "trading signals", "online broker", "forex", "forex broker", "cfd", "etf", "retirement plan", "buy gold", "precious metals"]),
 ("job", "Jobs and Work",
  "Job search, recruiting, staffing agencies, remote work, freelancing and work-from-home or earning schemes. Courses and degrees belong to Education and Courses.",
  ["jobs", "job search", "hiring", "remote job", "work from home", "part time job", "freelance", "side hustle", "make money online", "recruitment", "staffing agency", "resume", "career"]),
 ("leg", "Legal Services",
  "Lawyers, law firms, legal advice, notaries and bail bonds.",
  ["lawyer", "attorney", "law firm", "legal advice", "legal services", "personal injury", "divorce lawyer", "immigration lawyer", "notary", "bail bonds"]),
 ("lon", "Loans and Credit",
  "Personal, payday and student loans, mortgages, refinancing, buy now pay later, credit scores and debt relief. Credit cards belong to Banking and Personal Finance.",
  ["loan", "personal loan", "payday loan", "microloan", "installment loan", "car loan", "student loan", "cash advance", "bad credit", "mortgage", "refinance", "buy now pay later", "bnpl", "credit score", "debt relief", "debt consolidation"]),
 ("npo", "Non-Profit and Charity",
  "Charities, donations, fundraising, NGOs, civic and professional associations and public service announcements. Political donations belong to Politics, Government and Advocacy; religious charities belong to Religion, Astrology and Esoteric.",
  ["charity", "donate", "donation", "nonprofit", "non-profit", "fundraising", "volunteer", "ngo", "humanitarian aid", "sponsor a child"]),
 ("nut", "Nutra and Supplements",
  "Vitamins, dietary supplements, weight-loss products and services, keto and detox products, and non-prescription performance enhancers. Prescription and OTC medicines belong to Pharmaceuticals.",
  ["nutra", "supplements", "vitamins", "probiotics", "collagen", "protein powder", "weight loss", "diet pills", "fat burner", "slimming", "appetite suppressant", "keto", "detox", "male enhancement", "testosterone booster"]),
 ("pet", "Pets",
  "Pet food and supplies, veterinary care, grooming, pet sitting, breeders and adoption. Pet insurance belongs to Insurance.",
  ["pet food", "dog food", "cat food", "cat litter", "pet supplies", "veterinarian", "vet clinic", "dog grooming", "pet sitting", "pet adoption", "puppy", "kitten"]),
 ("phr", "Pharmaceuticals",
  "Prescription and over-the-counter medicines, vaccines, contraceptives and pharmacies. Supplements belong to Nutra and Supplements.",
  ["pharmacy", "online pharmacy", "drugstore", "prescription", "medication", "generic drugs", "pain relief", "allergy relief", "cold and flu", "birth control", "contraceptive", "vaccine"]),
 ("pol", "Politics, Government and Advocacy",
  "Elections, candidates, ballot measures, political causes and donations, and government or law-enforcement messages. Controversial social issues as a brand-safety signal belong to Ad Safety Risk.",
  ["election", "vote", "candidate", "political campaign", "political donation", "ballot", "referendum", "petition", "government services"]),
 ("rea", "Real Estate",
  "Buying, selling and renting homes and commercial property, realtors and property management. Mortgages belong to Loans and Credit; vacation rentals belong to Travel and Tourism.",
  ["real estate", "realtor", "property", "property management", "commercial property", "homes for sale", "house for sale", "apartment for rent", "apartments", "condo"]),
 ("rel", "Religion, Astrology and Esoteric",
  "Religious organizations, worship, prayer apps, religious items and causes, astrology, horoscopes, tarot and psychics.",
  ["religion", "church", "prayer", "bible", "spiritual", "astrology", "horoscope", "tarot", "psychic", "fortune telling", "numerology"]),
 ("ecm", "Retail and E-commerce",
  "General online and offline retail: marketplaces, department stores, deals and coupons, gifts, flowers, collectibles and auctions. Offers that sell one vertical's goods (electronics, clothing, food) belong to that vertical.",
  ["online store", "shop online", "marketplace", "department store", "outlet", "coupon", "discount code", "promo code", "black friday", "flash sale", "free shipping", "gift card", "flowers delivery", "collectibles", "antiques", "auction"]),
 ("sof", "Software and Online Services",
  "Desktop and mobile software, utilities, VPNs, antivirus, browser extensions, web hosting, domains, cloud and IT services. Games belong to Video Games; finance apps belong to their finance vertical.",
  ["software", "app download", "vpn", "antivirus", "password manager", "pc cleaner", "browser extension", "productivity app", "photo editor", "ai assistant", "saas", "cloud storage", "web hosting", "domain name", "website builder"]),
 ("spo", "Sports and Fitness",
  "Gyms, trainers, fitness classes and apps, sports leagues and sporting goods. Betting on sports belongs to Sports Betting; sports media belongs to Entertainment and Media.",
  ["gym", "fitness", "workout", "home gym", "fitness app", "personal trainer", "yoga", "martial arts", "sporting goods", "sports equipment", "bicycle", "golf", "fishing gear", "camping gear"]),
 ("bet", "Sports Betting",
  "Sportsbooks, bookmakers, live and esports betting, virtual sports and fantasy sports. Casino games belong to Gambling and Casino.",
  ["sports betting", "betting", "bet on", "bookmaker", "sportsbook", "odds", "live betting", "esports betting", "football betting", "horse racing betting", "betting tips", "fantasy sports", "daily fantasy"]),
 ("swp", "Sweepstakes, Surveys and Giveaways",
  "Prize draws, contests, giveaways, instant-win offers and paid surveys. Lotteries and games of chance for money belong to Gambling and Casino.",
  ["sweepstakes", "giveaway", "win a", "win an iphone", "instant win", "prize draw", "claim your prize", "spin the wheel", "contest", "free gift card", "survey", "paid survey", "surveys for money"]),
 ("tel", "Telecom and Internet",
  "Mobile plans, SIM and eSIM, home internet, broadband, home phone, TV packages and international calling. Phones themselves belong to Consumer Electronics.",
  ["mobile plan", "phone plan", "5g plan", "sim card", "prepaid sim", "esim", "roaming", "international calls", "internet provider", "home internet", "broadband", "fiber internet", "cable tv", "tv package"]),
 ("tob", "Tobacco and Vaping",
  "Cigarettes, cigars, smokeless tobacco, vapes, e-liquids and heated tobacco. Cannabis vapes belong to Cannabis and CBD.",
  ["tobacco", "cigarettes", "cigars", "vape", "vape juice", "e-cigarette", "nicotine pouches", "heated tobacco", "hookah"]),
 ("tra", "Travel and Tourism",
  "Flights, hotels, vacation rentals, cruises, rail, tours, travel packages and travel agencies. Travel insurance belongs to Insurance; car rental belongs to Automotive and Vehicles.",
  ["travel", "travel deals", "travel agency", "flights", "cheap flights", "flight tickets", "train tickets", "hotel", "hostel", "resort", "all inclusive", "vacation", "vacation rental", "holiday package", "cruise", "guided tours", "city tour"]),
 ("vid", "Video Games",
  "PC, console and mobile games, consoles and accessories, gaming software and esports. Betting on esports belongs to Sports Betting; gaming laptops belong to Consumer Electronics.",
  ["video game", "pc games", "mobile game", "online game", "game console", "playstation", "gaming", "mmorpg", "rpg game", "esports", "game download"]),
 ("wpn", "Weapons and Ammunition",
  "Firearms, ammunition, gun accessories, gun shows, hunting and shooting equipment, stun guns and other weapons.",
  ["guns", "firearms", "gun store", "ammunition", "ammo", "rifle", "pistol", "handgun", "crossbow", "airsoft", "taser", "stun gun", "pepper spray", "hunting knife"]),
 ("rsk", "Ad Safety Risk",
  "Ad products flagged as a brand-safety risk, including debated sensitive social issues. Use it as a risk marker rather than a commercial vertical.",
  ["ad safety risk", "debated social issue", "sensitive social issue", "controversial topic"]),
 ("unc", "Uncategorized",
  "Fallback for offers that fit no other vertical. It carries no IAB codes.",
  []),
]

codes = [v[0] for v in V]
assert len(codes) == len(set(codes)), "dup code"
for m in (AP20, AP10):
    bad = set(m.values()) - set(codes)
    assert not bad, bad


def norm(s):
    return " ".join(s.lower().split())


owner = {}
for code, name, _, kws in V:
    for p in [name] + kws:
        p = norm(p)
        if p in owner and owner[p] != code:
            raise SystemExit(f"phrase {p!r} on {owner[p]} and {code}")
        owner[p] = code


def tax(path):
    return json.load(open(f"{ROOT}/iab/datasets/adproduct/{path}"))["nodes"]


def collect(nodes, rules, cattax, skip=()):
    """(vertical, cattax, id, name) in tree order; first occurrence of an id wins."""
    out, seen = [], set()

    def walk(ns, chain):
        for n in ns:
            ch = chain + [n["id"]]
            keys = []
            for k in range(len(ch) - 1, -1, -1):
                if k > 0:
                    keys.append(ch[k - 1] + "/" + ch[k])
                keys.append(ch[k])
            hit = next((i for i in keys if i in rules), None)
            if hit is None:
                raise SystemExit(f"cattax {cattax}: {n['id']} {n['name']} has no rule")
            pair = (chain[-1] if chain else "") + "/" + n["id"]
            if pair not in skip and n["id"] not in seen:
                seen.add(n["id"])
                out.append((rules[hit], cattax, n["id"], n["name"]))
            walk(n.get("children", []), ch)

    walk(nodes, [])
    return out, seen


# Ad Product 1.0 uses 51 for both Ticket Services (27/51) and Coupe (54/51).
# 51 sits in the 47..52 run under 27, so Coupe is the typo and is left out.
rows3, seen3 = collect(tax("1.0.json"), AP10, 3, skip={"54/51"})
# Ad Product 1.1 keeps 1.0 ids and adds HFSS; it has no cattax of its own, so it shares cattax 3.
rows11, _ = collect(tax("1.1.json"), AP10 | {"80DV7O": "fod"}, 3, skip={"54/51"})
rows3 += [r for r in rows11 if r[2] not in seen3]
# The 2.0 -> 1.1 mapping names Health and Fitness Apps as 10; the dataset spells it 0.
rows3.append(("spo", 3, "10", "Health and Fitness Apps"))
rows8, _ = collect(tax("2.0.json"), AP20, 8)

by = {c: [] for c in codes}
for v, c, i, n in rows3 + rows8:
    by[v].append({"cattax": c, "id": i, "name": n})
for c in by:
    by[c].sort(key=lambda e: e["cattax"])  # stable: tree order within cattax

doc_nodes = []
for pos, (code, name, desc, kws) in enumerate(V, 1):
    n = {"id": pos, "r0_code": code, "name": name, "description": desc, "position": pos}
    if kws:
        n["keywords"] = kws
    if by[code]:
        n["iab"] = by[code]
    doc_nodes.append(n)

meta = {"id": "r0.adproduct.1.0", "kind": "taxonomy", "name": "Ad Product", "version": "1.0",
        "category_count": len(doc_nodes), "root_count": len(doc_nodes)}

q = lambda s: json.dumps(s, ensure_ascii=False)
L = ["{", '  "meta": {']
L += [f'    {q(k)}: {q(v)}' + ("," if i < len(meta) - 1 else "") for i, (k, v) in enumerate(meta.items())]
L += ["  },", '  "nodes": [']
for ni, n in enumerate(doc_nodes):
    L.append("    {")
    parts = []
    for k in ("id", "r0_code", "name", "description", "position"):
        parts.append([f'      {q(k)}: {q(n[k])}'])
    if "keywords" in n:
        parts.append(['      "keywords": ['] + [f'        {q(k)}' + ("," if i < len(n["keywords"]) - 1 else "") for i, k in enumerate(n["keywords"])] + ["      ]"])
    if "iab" in n:
        parts.append(['      "iab": ['] + [f'        {{ "cattax": {e["cattax"]}, "id": {q(e["id"])}, "name": {q(e["name"])} }}' + ("," if i < len(n["iab"]) - 1 else "") for i, e in enumerate(n["iab"])] + ["      ]"])
    for pi, p in enumerate(parts):
        if pi < len(parts) - 1:
            p[-1] += ","
        L += p
    L.append("    }" + ("," if ni < len(doc_nodes) - 1 else ""))
L += ["  ]", "}"]
out = f"{ROOT}/r0/datasets/adproduct/1.0.json"
open(out, "w", encoding="utf-8").write("\n".join(L) + "\n")
json.load(open(out))
print("nodes", len(doc_nodes), "cattax3", len(rows3), "cattax8", len(rows8))
