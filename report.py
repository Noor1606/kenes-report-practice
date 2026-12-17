# דוח לבוקר יום ראשון, למאיה. אבי כתב בלילה, ״עובד אצלי״.
# מריצים: python3 report.py
import json
from datetime import date, datetime
from report_lib import count_names, render_html


def make_report():
    f = open("data/requests.json", encoding="utf-8")
    rows = json.load(f)
    f.close()
    today = date.today()
    print("דוח בקשות המשתתפים ·", today.strftime("%d.%m.%Y"))
    print("=" * 40)
    print("סך הכול בקשות:", len(rows))
    open_rows = []
    for r in rows:
        if r["status"] != "טופל":
            open_rows.append(r)
    no_reply = 0
    for r in open_rows:
        if r["replied"] is None:
            no_reply = no_reply + 1
    print("פתוחות:", len(open_rows), "· מתוכן בלי שום תשובה:", no_reply)
    print()
    print("פתוחות לפי מטפל:")
    handlers = {}
    for r in open_rows:
        h = r["handler"]
        if h is None:
            h = "בלי מטפל"
        if h in handlers:
            handlers[h] = handlers[h] + 1
        else:
            handlers[h] = 1
    for h in sorted(handlers, key=lambda x: -handlers[x]):
        print("  ", h, handlers[h])
    print()
    total = 0
    waiting = []
    for r in rows:
        if r["topic"] == "החזר" and r["status"] == "מחכה לאישור":
            waiting.append(r)
            total = total + r["amount"]
    print("החזרים שמחכים לאישור:", len(waiting), "· סך הכול", total, "₪")
    for r in waiting:
        print("  ", r["name"], r["amount"], "₪ ·", r["received"])
    print()
    late = []
    for r in open_rows:
        d = datetime.strptime(r["received"], "%Y-%m-%d").date()
        if r["replied"] is None and (today - d).days > 3:
            late.append(r)
    print("בלי תשובה יותר מ־3 ימים:", len(late))
    for r in late[:5]:
        print("  ", r["received"], r["name"], "·", r["topic"])
    if len(late) > 5:
        print("   ועוד", len(late) - 5)
    print()
    counts = count_names(rows)
    print("כתבו יותר מפעם אחת:")
    for n in sorted(counts, key=lambda x: -counts[x]):
        if counts[n] > 1:
            print("  ", n, counts[n])
    page = render_html(counts)
    out = open("report.html", "w", encoding="utf-8")
    out.write(page)
    out.close()


make_report()
