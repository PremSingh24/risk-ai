from services.data_loader import (
    load_suppliers,
    load_inventory,
    load_news
)

from services.risk_engine import compute_risk
from core.intent_router import detect_intent


# ---------------- LOAD DATA ONCE ----------------
inventory_data = load_inventory()
supplier_data = load_suppliers()
news_data = load_news()


# ---------------- MAIN AGENT ----------------
def run_agent(query: str):
    """
    Main AI orchestrator
    """

    intent = detect_intent(query)

    results = []

    # ---------------- RISK ANALYSIS ----------------
    if intent == "risk_analysis":

        for supplier in supplier_data:

            risk = compute_risk(
                supplier,
                inventory_data,
                news_data
            )

            results.append(risk)

        # sort high risk first
        results = sorted(
            results,
            key=lambda x: x["risk_score"],
            reverse=True
        )

        return {
            "type": "risk_dashboard",
            "top_suppliers": results
        }

    # ---------------- SUPPLIER COMPARISON ----------------
    if intent == "supplier_comparison":

        top = []

        for s in supplier_data[:5]:

            top.append(compute_risk(
                s,
                inventory_data,
                news_data
            ))

        return {
            "type": "comparison",
            "data": top
        }

    # ---------------- INVENTORY ----------------
    if intent == "inventory_check":

        return {
            "type": "inventory",
            "data": inventory_data[:10]
        }

    # ---------------- GENERAL ----------------
    return {
        "type": "message",
        "response": "I can help with supplier risk, comparison, and inventory analysis."
    }