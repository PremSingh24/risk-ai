from services.llm_service import get_llm


def smart_route(query: str):
    q = query.lower()

    # reasoning-heavy queries
    if any(word in q for word in ["why", "explain", "compare", "risk", "trend"]):
        return [
            get_llm("azure/genailab-maas-gpt-40"),
            get_llm("azure_ai/genailab-maas-DeepSeek-R1")
        ]

    # fast queries
    return [
        get_llm("azure/genailab-maas-gpt-40-mini"),
        get_llm("azure/genailab-maas-gpt-35-turbo")
    ]