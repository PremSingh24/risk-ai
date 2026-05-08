class RecommendationEngine:

    def optimize_supplier_network(
        self,
        current_suppliers,
        all_suppliers,
        risk_engine
    ):

        optimized_suppliers = []

        current_total_risk = 0

        optimized_total_risk = 0

        recommendations = []

        for supplier in current_suppliers:

            current_risk = risk_engine.calculate_risk(
                supplier
            )

            current_total_risk += current_risk

            better_options = []

            for alt in all_suppliers:

                if (
                    alt["supplier_id"] != supplier["supplier_id"]
                    and alt["category"] == supplier["category"]
                ):

                    alt_risk = risk_engine.calculate_risk(
                        alt
                    )

                    if alt_risk < current_risk:

                        better_options.append(
                            (alt, alt_risk)
                        )

            better_options = sorted(
                better_options,
                key=lambda x: x[1]
            )

            if better_options:

                best_supplier = better_options[0][0]

                best_risk = better_options[0][1]

                optimized_suppliers.append(
                    best_supplier
                )

                optimized_total_risk += best_risk

                recommendations.append({

                    "current_supplier":
                    supplier["supplier_name"],

                    "recommended_supplier":
                    best_supplier["supplier_name"],

                    "current_risk":
                    round(current_risk, 2),

                    "optimized_risk":
                    round(best_risk, 2)
                })

            else:

                optimized_suppliers.append(
                    supplier
                )

                optimized_total_risk += current_risk

        current_avg = round(
            current_total_risk / len(current_suppliers),
            2
        )

        optimized_avg = round(
            optimized_total_risk / len(current_suppliers),
            2
        )

        return {

            "current_risk": current_avg,

            "optimized_risk": optimized_avg,

            "recommendations": recommendations,

            "optimized_suppliers":
            optimized_suppliers
        }