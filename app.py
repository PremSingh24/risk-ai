import streamlit as st
import pandas as pd
import plotly.express as px

from services.data_loader import DataLoader
from services.risk_engine import RiskEngine
from services.recommendation_engine import RecommendationEngine
from services.news_api_service import NewsAPIService
from services.sentiment_service import SentimentService
from services.llm_service import LLMService

from services.guardrails import Guardrails

guardrails = Guardrails()

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="AI Supplier Risk Platform",
    layout="wide"
)

st.title("AI-Driven Supplier Risk Assessment Platform")


# ---------------------------------------------------
# LOAD SERVICES
# ---------------------------------------------------

loader = DataLoader()

risk_engine = RiskEngine()

recommendation_engine = RecommendationEngine()

news_service = NewsAPIService()

sentiment_service = SentimentService()


# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------

all_suppliers = loader.get_suppliers()

current_suppliers = loader.get_current_suppliers()

events = loader.get_events()

weather = loader.get_weather()


# ---------------------------------------------------
# FETCH GLOBAL NEWS
# ---------------------------------------------------

market_news = news_service.fetch_supplier_news(
    "global supply chain disruption"
)

global_sentiment_score = 0

if market_news:

    combined_text = ""

    for article in market_news[:5]:

        title = article.get("title", "")
        description = article.get("description", "")

        combined_text += f"{title} {description} "

    sentiment_result = sentiment_service.analyze_text(
        combined_text
    )

    global_sentiment_score = sentiment_result["score"]


# ---------------------------------------------------
# CALCULATE SUPPLIER RISKS
# ---------------------------------------------------

supplier_rows = []

total_risk = 0

predicted_total_risk = 0

optimization_result = (
        recommendation_engine
        .optimize_supplier_network(
            current_suppliers,
            all_suppliers,
            risk_engine
        )
    )

for idx, supplier in enumerate(current_suppliers):

    risk_score = risk_engine.calculate_risk(
        supplier,
        global_sentiment_score
    )

    total_risk += risk_score

    predicted_total_risk += optimization_result["optimized_risk"]

    supplier_rows.append({
        "Supplier": supplier["supplier_name"],
        "Supplier ID": supplier["supplier_id"],
        "Country": supplier["country"],
        "Region": supplier["region"],
        "Category": supplier["category"],
        "Risk Score": risk_score,
        "Predicted Risk": optimization_result["optimized_risk"],
        "optimized_suppliers":optimization_result["optimized_suppliers"][idx]["supplier_name"]
    })


# ---------------------------------------------------
# CREATE DATAFRAME
# ---------------------------------------------------

df = pd.DataFrame(supplier_rows)

df = df.sort_values(
    by="Risk Score",
    ascending=False
)


# ---------------------------------------------------
# KPI METRICS
# ---------------------------------------------------

average_risk = round(
    total_risk / len(df),
    2
)

predicted_average_risk = round(
    predicted_total_risk / len(df),
    2
)

col1, col2, col3, col4 = st.columns(4)


with col1:
    st.metric(
        "Total Suppliers",
        100
    )

with col2:
    st.metric(
        "Active Suppliers",
        len(df)
    )

with col3:
    st.metric(
        "Current Risk",
        average_risk
    )

with col4:
    st.metric(
        "Predicted Risk",
        predicted_average_risk
    )


# ---------------------------------------------------
# SEARCH BAR
# ---------------------------------------------------

st.subheader("Search Supplier")

search_term = st.text_input(
    "Search by supplier, country, or category"
)

filtered_df = df.copy()

if search_term:

    filtered_df = df[
        df.apply(
            lambda row:
            search_term.lower() in str(row).lower(),
            axis=1
        )
    ]


# ---------------------------------------------------
# SIDEBAR ALERTS
# ---------------------------------------------------

st.sidebar.title("AI Alerts")

high_risk_df = df[
    df["Risk Score"] > 70
]

if len(high_risk_df) > 0:

    for _, row in high_risk_df.iterrows():

        st.sidebar.warning(
            f"""
            ⚠ {row['Supplier']}
            
            Risk Score: {row['Risk Score']}
            """
        )

else:

    st.sidebar.success(
        "No critical supplier risks detected."
    )


# ---------------------------------------------------
# WEATHER ALERTS
# ---------------------------------------------------

st.sidebar.subheader("Weather Risks")

for weather_item in weather[:5]:

    st.sidebar.info(
        f"""
        🌧 {weather_item['country']}
        
        {weather_item['risk_type']} risk
        
        Impact: {weather_item['predicted_supply_impact']}
        """
    )


# ---------------------------------------------------
# SUPPLIER TABLE
# ---------------------------------------------------

st.subheader("Active Supplier Risk Overview")

st.dataframe(
    filtered_df,
    use_container_width=True
)

optimized_rows = []

st.subheader("Suggested Supplier Risk Overview")

for supplier in optimization_result[
    "optimized_suppliers"
]:

    optimized_rows.append({

        "Supplier":
        supplier["supplier_name"],

        "Country":
        supplier["country"],

        "Category":
        supplier["category"],

        "Financial Risk":
        supplier["financial_risk_score"],

        "Delivery Rate":
        supplier["on_time_delivery_rate"],

        "Compliance":
        supplier["compliance_score"]
    })

optimized_df = pd.DataFrame(
    optimized_rows
)

st.dataframe(
    optimized_df,
    use_container_width=True
)

# ---------------------------------------------------
# RISK SCORE BAR CHART
# ---------------------------------------------------

st.subheader("Active Supplier Risk Scores")

fig = px.bar(
    filtered_df,
    x="Supplier",
    y="Risk Score",
    color="Risk Score",
    hover_data=["Country", "Category"],
    title="Supplier Risk Analysis"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# ---------------------------------------------------
# CURRENT VS PREDICTED RISK
# ---------------------------------------------------

st.subheader("Current vs Predicted Risk")

comparison_fig = px.line(
    filtered_df,
    x="Supplier",
    y=["Risk Score", "Predicted Risk"],
    markers=True,
    title="Risk Reduction After AI Recommendations"
)

st.plotly_chart(
    comparison_fig,
    use_container_width=True
)


# # ---------------------------------------------------
# # LIVE NEWS SECTION
# # ---------------------------------------------------

# st.subheader("Live Supply Chain News")

# if market_news:

#     for article in market_news[:5]:

#         title = article.get("title", "No Title")

#         description = article.get(
#             "description",
#             "No Summary"
#         )

#         source = article.get(
#             "source",
#             {}
#         ).get(
#             "name",
#             "Unknown"
#         )

#         st.info(
#             f"""
#             📰 {title}
            
#             Source: {source}
            
#             {description}
#             """
#         )

# else:

#     st.warning(
#         "No live news available."
#     )


# ---------------------------------------------------
# AI EXECUTIVE SUMMARY
# ---------------------------------------------------

st.subheader("AI Executive Summary")

high_risk_suppliers = len(
    df[df["Risk Score"] > 70]
)

summary_text = f"""
Current supply chain risk is {average_risk}.

The system identified {high_risk_suppliers} high-risk suppliers.

Primary risk drivers:
- geopolitical instability
- delivery delays
- weather disruptions
- negative market sentiment

AI recommendations are projected to reduce
overall supplier risk from {average_risk}
to {predicted_average_risk}.

Recommended strategy:
- diversify supplier allocation
- reduce dependency on high-risk regions
- increase allocation to stable suppliers
"""

st.success(summary_text)


# ---------------------------------------------------
# SUPPLIER DETAIL EXPANDERS
# ---------------------------------------------------

# st.subheader("Supplier Insights")

# for _, row in filtered_df.iterrows():

#     with st.expander(f"{row['Supplier']}"):

#         st.write(f"Supplier ID: {row['Supplier ID']}")
#         st.write(f"Country: {row['Country']}")
#         st.write(f"Region: {row['Region']}")
#         st.write(f"Category: {row['Category']}")

#         st.write(f"Current Risk: {row['Risk Score']}")
#         st.write(f"Predicted Risk: {row['Predicted Risk']}")

#         if row["Risk Score"] > 70:

#             st.error("High Risk Supplier")

#         elif row["Risk Score"] > 50:

#             st.warning("Medium Risk Supplier")

#         else:

#             st.success("Low Risk Supplier")

#         st.success(
#             f"""
#             AI Recommendation:
            
#             {row['Recommendation']}
#             """
#         )


# ---------------------------------------------------
# RISK EVENTS
# ---------------------------------------------------

st.subheader("Recent Supplier Risk Events")

for event in events[:10]:

    severity = event["severity"]

    message = f"""
    Event Type: {event['event_type']}
    
    Supplier ID: {event['supplier_id']}
    
    Severity: {severity}
    
    Recommended Action:
    {event['recommended_action']}
    """

    if severity == "critical":

        st.error(message)

    elif severity == "high":

        st.warning(message)

    else:

        st.info(message)


# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------

st.markdown("---")

st.caption(
    """
    AI-Powered Supplier Risk Intelligence Platform
    
    Features:
    - Live supply chain news monitoring
    - Supplier risk scoring
    - Predictive AI recommendations
    - Risk reduction simulation
    - Weather and geopolitical intelligence
    """
)

st.markdown("---")

st.subheader("AI Supply Chain Assistant")

st.markdown("""
### Example Questions
- Which supplier is lowest risk?
- Recommend suppliers for electronics
- Why is Shenzhen Precision Logic risky?
- Which suppliers are impacted by weather disruptions?
- Suggest alternate suppliers for packaging
""")

user_query = st.chat_input(
    "Ask about suppliers, risks, logistics, or inventory..."
)

supplier_context = filtered_df.head(15).to_string()

if user_query:

    allowed = guardrails.is_allowed(
        user_query
    )

    if not allowed:

        st.warning(
            """
            This assistant is restricted to:

            - supplier analysis
            - supply chain intelligence
            - logistics risk
            - procurement insights
            - inventory planning
            - vendor recommendations
            """
        )

    else:

        with st.spinner(
            "Analyzing supplier network..."
        ):

            try:

                llm_service = LLMService()

                response = llm_service.supplier_chat(
                    user_query,
                    supplier_context
                )

                st.success(response)

            except Exception as e:

                st.error(
                    f"Chat Error: {str(e)}"
                )