def detect_intent(query: str):
    """
    Lightweight intent classifier (rule-based for hackathon speed)
    """

    q = query.lower()

    # ---------------- RISK RELATED ----------------
    if any(word in q for word in [
        "risk", "safe", "safe supplier", "danger", "exposure", "problem"
    ]):
        return "risk_analysis"

    # ---------------- COMPARISON ----------------
    if any(word in q for word in [
        "compare", "best supplier", "which supplier", "better", "vs"
    ]):
        return "supplier_comparison"

    # ---------------- INVENTORY ----------------
    if any(word in q for word in [
        "stock", "inventory", "available", "quantity", "warehouse"
    ]):
        return "inventory_check"

    return "general_query"