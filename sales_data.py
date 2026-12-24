"""Practice data of the Power BI & Excel Business Analyst internship (CareerByteCode). Plain Python 3, nothing to install.
Every set (1-20) is a retail chain with 4 stores. The scripts write CSV files you load into Power BI Desktop (free, Windows),
Excel, or Google Sheets + Looker Studio, and print the exact numbers your cards, tables and charts must show. If your
number and the script's number match, your report page is right. sales() is 6 months of sales lines, typed by people,
so it has the usual mess: extra spaces, text in number columns, a blank region and copied rows."""
import random

CHAINS = ["Anna Stores", "Kumar Retail", "Green Basket", "Sri Fashions", "Book Corner", "Fresh Choice", "Spark Home",
          "Glow Beauty", "Fit Gear", "Paws Mart", "Toy World", "Sweet Treats", "Print Plus", "Cycle Hub", "Herbal Life",
          "Pizza Express Mart", "Shoe Street", "Craft Corner", "Tech Point", "Flower Mart"]
CITIES = ["Chennai", "Madurai", "Bengaluru", "Coimbatore", "Pune", "Hyderabad", "Kochi", "Mumbai", "Delhi", "Jaipur",
          "Lucknow", "Kolkata", "Ahmedabad", "Mysuru", "Trichy", "Chandigarh", "Indore", "Goa", "Vizag", "Puducherry"]
REGIONS = ["North", "South", "East", "West"]
CATS = {"Home": ["Lamp", "Cushion", "Mug", "Clock"], "Fashion": ["T-shirt", "Jeans", "Cap", "Socks"],
        "Electronics": ["Earbuds", "Charger", "Cable", "Speaker"], "Grocery": ["Rice", "Oil", "Tea", "Biscuits"]}
MONTHS = ["2026-06", "2026-07", "2026-08", "2026-09", "2026-10", "2026-11"]


def shop(s):
    s = max(1, min(20, int(s)))
    return {"set": s, "biz": CHAINS[s - 1], "city": CITIES[s - 1], "kind": "retail chain with 4 stores"}


def stores(s):
    c = CITIES[int(s) - 1]
    return [{"store": f"{c} {r}", "region": r} for r in REGIONS]


def products(s):
    r = random.Random(5200 + int(s)); out = []
    for cat in sorted(CATS):
        for p in CATS[cat]:
            out.append({"product": p, "category": cat, "price": r.randint(2, 60) * 20})   # multiples of 20: every discount gives whole rupees
    return out


def targets(s):
    """Monthly sales target per store (rupees)."""
    r = random.Random(5300 + int(s)); return {st["store"]: r.randint(25, 45) * 1000 for st in stores(s)}


def sales(s, months=None):
    """Clean truth: a list of dicts (order_id, date, store, region, product, category, qty, price, discount, returned)."""
    r = random.Random(5400 + int(s)); P = products(s); S = stores(s); out = []; oid = 10000
    for m in (months or MONTHS):
        for day in range(1, 29):
            for _ in range(r.randint(1, 4)):
                oid += 1; st = r.choice(S); p = r.choice(P)
                out.append({"order_id": oid, "date": f"{m}-{day:02d}", "store": st["store"], "region": st["region"], "product": p["product"],
                            "category": p["category"], "qty": r.randint(1, 5), "price": p["price"], "discount": r.choice([0, 0, 0, 5, 10]),
                            "returned": "yes" if r.random() < 0.05 else "no"})
    return out


def raw_lines(s, months=None):
    """The same sales as a typed CSV: spaces around words, 'qty' sometimes written as text (' 3 '), 6 blank regions and 5 copied rows."""
    r = random.Random(5500 + int(s)); rows = ["order_id,date,store,region,product,category,qty,price,discount,returned"]
    data = sales(s, months)
    for x in data:
        reg = x["region"]; prod = x["product"] if r.random() < 0.9 else f" {x['product']} "
        qty = str(x["qty"]) if r.random() < 0.9 else f" {x['qty']} "
        rows.append(f"{x['order_id']},{x['date']},{x['store']},{reg},{prod},{x['category']},{qty},{x['price']},{x['discount']},{x['returned']}")
    for k in r.sample(range(1, len(rows)), 6):
        p = rows[k].split(","); p[3] = ""; rows[k] = ",".join(p)
    for k in r.sample(range(1, len(rows)), 5):
        rows.insert(k + 1, rows[k])
    return rows


def net(x):
    """Net sales of one line in whole rupees: qty x price less the discount percent; a returned line counts 0."""
    return 0 if x["returned"] == "yes" else round(x["qty"] * x["price"] * (100 - x["discount"]) / 100)


def compare(day, expected):
    """Print what your report must show. If answers/day-NN.txt exists (lines like  Total sales = 813909 ), say which match."""
    path = f"answers/day-{int(day):02d}.txt"; mine = {}
    if __import__("os").path.isfile(path):
        for line in open(path, encoding="utf-8"):
            if "=" in line:
                k, v = line.split("=", 1); mine[k.strip().lower()] = v.strip().replace(",", "").replace("Rs", "").strip()
    print("Your report must show:")
    for k, v in expected.items():
        got = mine.get(k.lower())
        tag = "" if got is None else ("  MATCH" if got == str(v) else f"  DIFFERENT (you wrote {got})")
        print(f"  {k} = {v}{tag}")
    if not mine:
        print(f"(Optional: write your numbers in {path}, one 'name = number' per line, and run again to compare.)")
