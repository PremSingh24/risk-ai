import os
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI

load_dotenv()


# ---------------- ENV VARIABLES ----------------
AZURE_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
API_KEY = os.getenv("OPENAI_API_KEY")
API_VERSION = os.getenv("OPENAI_API_VERSION")


# ---------------- MODEL MAPPING ----------------
MODEL_DEPLOYMENTS = {
    # Fast / cheap
    "azure/genailab-maas-gpt-35-turbo": "azure/genailab-maas-gpt-35-turbo",
    "azure/genailab-maas-gpt-4o-mini": "azure/genailab-maas-gpt-4o-mini",

    # Balanced
    "azure/genailab-maas-gpt-4o": "azure/genailab-maas-gpt-4o",

    # Reasoning / heavy
    "azure_ai/genailab-maas-DeepSeek-R1": "azure_ai/genailab-maas-DeepSeek-R1",
    "azure_ai/genailab-maas-DeepSeek-V3-0324": "azure_ai/genailab-maas-DeepSeek-V3-0324",
    "azure_ai/genailab-maas-Llama-3.3-70B-Instruct": "azure_ai/genailab-maas-Llama-3.3-70B-Instruct",
    "azure_ai/genailab-maas-Phi-4-reasoning": "azure_ai/genailab-maas-Phi-4-reasoning",
}


# ---------------- GET LLM ----------------
def get_llm(model_name: str, temperature: float = 0.3):
    """
    Returns Azure LLM instance based on model name.
    """

    if model_name not in MODEL_DEPLOYMENTS:
        raise ValueError(f"Model {model_name} not configured")

    deployment_name = MODEL_DEPLOYMENTS[model_name]

    return AzureChatOpenAI(
        azure_deployment=deployment_name,
        api_key=API_KEY,
        azure_endpoint=AZURE_ENDPOINT,
        api_version=API_VERSION,
        temperature=temperature,
    )


# ---------------- SAFE CALL WRAPPER ----------------
def call_llm(llm, prompt: str):
    """
    Standardized LLM call.
    """
    response = llm.invoke(prompt)
    return response.content


# ---------------- TEST FUNCTION ----------------
if __name__ == "__main__":
    llm = get_llm("azure/genailab-maas-gpt-4o-mini")

    response = call_llm(llm, "Hello, are you working?")

    print(response)