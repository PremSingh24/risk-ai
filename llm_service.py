import os

from dotenv import load_dotenv

from langchain_openai import AzureChatOpenAI


load_dotenv()


class LLMService:

    def __init__(self):

        self.llm = AzureChatOpenAI(

            azure_deployment="azure/genailab-maas-gpt-4o-mini",

            api_key=os.getenv("OPENAI_API_KEY"),

            azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),

            api_version=os.getenv("OPENAI_API_VERSION"),

            temperature=0.3
        )

    def generate_summary(self, context):

        prompt = f"""
        You are an AI-powered supply chain risk analyst.

        Analyze the following supplier risk data and provide:

        1. Executive summary
        2. Key risk factors
        3. Recommended actions
        4. Risk mitigation suggestions

        Supplier Data:
        {context}

        Keep the response concise, professional, and business-focused.
        """

        response = self.llm.invoke(prompt)

        return response.content

        
    
    def supplier_chat(
        self,
        user_query,
        supplier_context
    ):

        prompt = f"""
        You are an AI assistant for a supply chain
        risk assessment platform.

        Help users with:
        - supplier analysis
        - risk insights
        - vendor recommendations
        - logistics and delivery risks
        - weather disruptions
        - inventory planning

        If the question is unrelated to supply chain
        or suppliers, politely guide the user back
        to supply chain topics.

        User Question:
        {user_query}

        Supplier Information:
        {supplier_context}

        Provide a concise and professional response.
        """

        response = self.llm.invoke(prompt)

        return response.content