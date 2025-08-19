def parse_filters(query):
    filters = {}
    if "under $50" in query.lower():
        filters["price"] = 50
    if "blue" in query.lower():
        filters["name__contains"] = "Blue"
    return filters

