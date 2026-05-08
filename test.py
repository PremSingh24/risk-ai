from services.llm_service import LLMService

llm = LLMService()

query = "Which supplier is safest for electronics?"

context = """
Supplier: Shenzhen Precision Logic
Category: electronics
Risk Score: 78

Supplier: Vietnam Tech Components
Category: electronics
Risk Score: 42

Supplier: Seoul Semiconductor Hub
Category: electronics
Risk Score: 35
"""

response = llm.supplier_chat(
    query,
    context
)

print(response)