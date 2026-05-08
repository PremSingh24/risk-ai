class RiskEngine:

    def calculate_risk(
        self,
        supplier,
        live_sentiment_score=0
    ):

        financial_risk = supplier["financial_risk_score"]

        delivery_risk = 100 - supplier["on_time_delivery_rate"]

        compliance_risk = 100 - supplier["compliance_score"]

        defect_risk = supplier["defect_rate"] * 10

        geo_risk = supplier["geo_risk_score"]

        utilization_risk = supplier["current_utilization_percent"]

        sentiment_risk = 50

        if live_sentiment_score < 0:
            sentiment_risk = abs(live_sentiment_score) * 100

        total_risk = (
            financial_risk * 0.25 +
            delivery_risk * 0.20 +
            compliance_risk * 0.15 +
            defect_risk * 0.10 +
            geo_risk * 0.10 +
            utilization_risk * 0.10 +
            sentiment_risk * 0.10
        )

        return round(total_risk, 2)