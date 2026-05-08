class Guardrails:

    def __init__(self):

        self.allowed_keywords = [

            # supplier
            "supplier",
            "vendor",
            "procurement",
            "inventory",
            "supply chain",
            "logistics",
            "shipment",
            "delivery",
            "warehouse",

            # risk
            "risk",
            "weather",
            "flood",
            "compliance",
            "financial",
            "delay",
            "disruption",

            # products
            "electronics",
            "packaging",
            "food",
            "chemicals",

            # operations
            "allocation",
            "stock",
            "forecast",
            "distribution",
            "capacity"
        ]

    def is_allowed(self, query):

        query = query.lower()

        for keyword in self.allowed_keywords:

            if keyword in query:
                return True

        return False