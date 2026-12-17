def count_names(rows):
    counts = {}
    for r in rows:
        name = r["name"].strip()
        if name in counts:
            counts[name] = counts[name] + 1
        else:
            counts[name] = 1
    return counts

def render_html(counts):
    """Return an HTML page listing names that wrote more than once."""
    lines = []
    lines.append('<html dir="rtl"><head><meta charset="utf-8"></head><body>')
    lines.append("<h1>כתבו יותר מפעם אחת</h1>")
    lines.append("<ul>")
    for name in counts:
        if counts[name] > 1:
            lines.append("<li>" + name + " " + str(counts[name]) + "</li>")
    lines.append("</ul>")
    lines.append("</body></html>")
    return "\n".join(lines)