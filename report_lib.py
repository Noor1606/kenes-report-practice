def count_names(rows):
    counts = {}
    for r in rows:
        name = r["name"].strip()
        if name in counts:
            counts[name] = counts[name] + 1
        else:
            counts[name] = 1
    return counts