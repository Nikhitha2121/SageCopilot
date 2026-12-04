
from agents.planner_agent import create_plan
from utils.pdf_report import generate_pdf_report
import plotly.express as px
import streamlit as st
import pandas as pd

from agents.query_agent import process_question
from agents.analysis_agent import analyze_result
from agents.visualization_agent import create_visualization
from agents.report_agent import generate_report

from database.schema_manager import (
    get_connection,
    get_table_statistics
)


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="SageCopilot",
    page_icon="📊",
    layout="wide"
)


# --------------------------------------------------
# 2. SESSION STATE INITIALIZATION
# --------------------------------------------------

defaults = {
    "attempts": [],
    "total_attempts": 0,
    "question": "",
    "sql": "",
    "result": None,
    "analysis": "",
    "figure": None,
    "chart_type": "",
    "report": "",
    "plan": None,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# --------------------------------------------------
# 3. APPLICATION TITLE
# --------------------------------------------------


# --------------------------------------------------
# MAIN DASHBOARD HEADER
# --------------------------------------------------

st.markdown("""
<div style="
    background: linear-gradient(120deg, #312E81, #6D28D9, #4338CA);
    padding: 30px;
    border-radius: 16px;
    margin-bottom: 25px;
">
    <h1 style="color:white; margin-bottom:8px;">
        🤖 SageCopilot
    </h1>
    <h3 style="color:#E0E7FF; font-weight:400;">
        Your Autonomous AI Data Science Assistant
    </h3>
    <p style="color:#DDD6FE; font-size:16px;">
        Transform natural language questions into SQL queries,
        intelligent analysis, visualizations and automated reports.
    </p>
    <span style="
        background:#312E81;
        padding:6px 12px;
        border-radius:20px;
        color:white;
        font-size:12px;
    ">
        POWERED BY QWEN 2.5
    </span>
    <span style="
        background:#312E81;
        padding:6px 12px;
        border-radius:20px;
        color:white;
        font-size:12px;
        margin-left:8px;
    ">
        AUTONOMOUS AI AGENTS
    </span>
</div>
""", unsafe_allow_html=True)

st.divider()

# --------------------------------------------------
# PROFESSIONAL DASHBOARD STYLING
# --------------------------------------------------

st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    [data-testid="stMetric"] {
        background-color: #151E32;
        border: 1px solid #293650;
        padding: 18px;
        border-radius: 12px;
    }

    [data-testid="stMetricLabel"] {
        color: #A5B4FC;
    }

    [data-testid="stMetricValue"] {
        color: #FFFFFF;
    }

    .stButton > button {
        border-radius: 8px;
        font-weight: 600;
        min-height: 42px;
    }

    div[data-testid="stExpander"] {
        border: 1px solid #293650;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.title("🤖 SageCopilot")

    st.caption("AUTONOMOUS DATA SCIENCE PLATFORM")

    st.divider()

    st.subheader("📌 Project Information")

    st.write("**Project:** SageCopilot")

    st.write("**Domain:** Autonomous AI Agents")

    st.write("**LLM:** Qwen 2.5 (3B)")

    st.write("**Database:** SQLite")

    st.write("**Dataset:** Metro Traffic Volume")

    st.divider()

    st.subheader("⚙️ AI Agents")

    st.success("Planner Agent")

    st.success("SQL Agent")

    st.success("Analysis Agent")

    st.success("Visualization Agent")

    st.success("Report Agent")

    st.divider()

    st.subheader("📊 System Information")

    st.write("Framework: Streamlit")

    st.write("Language: Python")

    st.write("LLM Runtime: Ollama")

    st.divider()

    st.caption("SageCopilot | 2026")


# --------------------------------------------------
# 4. DASHBOARD METRICS
# --------------------------------------------------


# --------------------------------------------------
# 4. PROFESSIONAL DASHBOARD METRICS
# --------------------------------------------------

st.subheader("📊 Traffic Dataset Overview")

try:
    stats = get_table_statistics()

    st.caption(
        "Key performance indicators from the Metro Interstate Traffic dataset"
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="📁 Total Records",
            value=f"{stats['total_records']:,}",
            help="Total number of records in the dataset"
        )

    with col2:
        st.metric(
            label="🚗 Average Traffic",
            value=f"{stats['average_traffic']:,.2f}",
            help="Average traffic volume"
        )

    with col3:
        st.metric(
            label="📈 Maximum Traffic",
            value=f"{stats['maximum_traffic']:,.0f}",
            help="Highest recorded traffic volume"
        )

    with col4:
        st.metric(
            label="📉 Minimum Traffic",
            value=f"{stats['minimum_traffic']:,.0f}",
            help="Lowest recorded traffic volume"
        )

    st.caption(
        "Dataset: Metro Interstate Traffic Volume | "
        "Source: Local SQLite Database"
    )

except Exception as error:
    st.error(
        f"Unable to load dashboard statistics: {error}"
    )

st.divider()


 


# --------------------------------------------------
# 5. AI DATA QUERY WORKSPACE
# --------------------------------------------------

st.divider()

st.subheader("💬 Ask SageCopilot")

st.caption(
    "Describe your data question in natural language. "
    "Your AI agents will plan and execute the task."
)

sample_questions = [
    "What is the average traffic volume?",
    "What is the maximum traffic volume?",
    "What is the average traffic volume for each weather condition?",
    "Which weather condition has the highest average traffic?",
    "Show the traffic volume for the top 10 records.",
    "What is the average temperature?"
]

selected_question = st.selectbox(
    "Try a sample question:",
    ["Select a question"] + sample_questions
)

default_question = (
    selected_question
    if selected_question != "Select a question"
    else ""
)

question = st.text_area(
    "Enter your question:",
    value=default_question,
    placeholder="Example: Compare average traffic volume across different weather conditions...",
    height=100
)

st.caption(
    "Example: Ask questions about traffic, weather, "
    "temperature, holidays and traffic patterns."
)


# --------------------------------------------------
# 7. PROCESS USER QUESTION
# --------------------------------------------------

if st.button(
    "🚀 Analyze Data",
    type="primary",
    use_container_width=True
):

    if not question.strip():

        st.warning("Please enter a question.")

    else:

        try:

            # Clear previous results
            st.session_state["result"] = None
            st.session_state["figure"] = None
            st.session_state["analysis"] = ""
            st.session_state["report"] = ""

            with st.spinner(
                "SageCopilot is planning your task..."
            ):

                # Agent 1: Planner
                plan = create_plan(question)

                st.session_state["plan"] = plan

            with st.spinner(
                "SageCopilot is executing your plan..."
            ):

                # Agent 2: SQL generation and execution
                response = process_question(question)

                sql_query = response["sql"]
                result = response["result"]

                # Agent 3: Data analysis
                if plan.get("analysis", True):

                    analysis = analyze_result(
                        question,
                        sql_query,
                        result
                    )

                else:

                    analysis = (
                        "Analysis skipped by the planner."
                    )

                # Agent 4: Visualization
                if plan.get("visualization", True):

                    fig, chart_type = create_visualization(
                        result
                    )

                else:

                    fig = None
                    chart_type = "Skipped by planner"

                # Agent 5: Report generation
                if plan.get("report", True):

                    report = generate_report(
                        question,
                        sql_query,
                        result,
                        analysis
                    )

                else:

                    report = (
                        "Report generation skipped by the planner."
                    )

                # Save all results
                st.session_state["question"] = question
                st.session_state["sql"] = sql_query
                st.session_state["result"] = result
                st.session_state["analysis"] = analysis
                st.session_state["figure"] = fig
                st.session_state["chart_type"] = chart_type
                st.session_state["report"] = report

                st.session_state["attempts"] = (
                    response["attempts"]
                )

                st.session_state["total_attempts"] = (
                    response["total_attempts"]
                )
                st.success(
                "✅ SageCopilot successfully completed the execution plan!"
            )

                st.toast(
    "Analysis completed successfully!",
    icon="🎉"
)

        except Exception as error:

            st.error(
                f"An error occurred: {error}"
            )



# --------------------------------------------------
# 8. PROFESSIONAL RESULTS DASHBOARD
# --------------------------------------------------

if st.session_state["result"] is not None:

    st.divider()

    st.subheader("📊 SageCopilot Analysis Workspace")

    st.caption(
        "Explore the execution plan, SQL, results, "
        "visualizations and AI-generated reports."
    )

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "🧠 Execution Plan",
        "💻 SQL Query",
        "📋 Results",
        "📈 Visualization",
        "🤖 AI Analysis",
        "📄 Reports"
    ])

    # --------------------------------------------------
    # TAB 1: EXECUTION PLAN
    # --------------------------------------------------

    with tab1:

        st.subheader("Autonomous Execution Plan")

        st.json(st.session_state["plan"])

        st.divider()

        st.subheader("Agent Execution History")

        st.write(
            "Total attempts:",
            st.session_state["total_attempts"]
        )

        for attempt in st.session_state["attempts"]:

            with st.expander(
                f"Attempt {attempt['attempt']} - "
                f"{attempt['status']}"
            ):

                st.code(
                    attempt["sql"],
                    language="sql"
                )

                if attempt["error"]:
                    st.error(attempt["error"])
                else:
                    st.success("Query executed successfully.")

    # --------------------------------------------------
    # TAB 2: SQL QUERY
    # --------------------------------------------------

    with tab2:

        st.subheader("Generated SQL Query")

        st.code(
            st.session_state["sql"],
            language="sql"
        )

        st.caption(
            "SQL query generated by the autonomous SQL agent."
        )

    # --------------------------------------------------
    # TAB 3: QUERY RESULTS
    # --------------------------------------------------

    with tab3:

        st.subheader("Query Results")

        result = st.session_state["result"]

        st.dataframe(
            result,
            use_container_width=True
        )

        csv_data = result.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="📥 Download Results as CSV",
            data=csv_data,
            file_name="sagecopilot_results.csv",
            mime="text/csv"
        )

    # --------------------------------------------------
    # TAB 4: VISUALIZATION
    # --------------------------------------------------

    with tab4:

        st.subheader("Data Visualization")

        if st.session_state["figure"] is not None:

            st.write(
                "Recommended chart:",
                st.session_state["chart_type"]
            )

            st.plotly_chart(
                st.session_state["figure"],
                use_container_width=True
            )

        else:

            st.info(
                "A visualization is not suitable for this query result."
            )

    # --------------------------------------------------
    # TAB 5: AI ANALYSIS
    # --------------------------------------------------

    with tab5:

        st.subheader("AI-Generated Data Analysis")

        st.write(
            st.session_state["analysis"]
        )

    # --------------------------------------------------
    # TAB 6: REPORTS
    # --------------------------------------------------

    with tab6:

        st.subheader("Generated Report")

        st.markdown(
            st.session_state["report"]
        )

        try:

            pdf_data = generate_pdf_report(
                st.session_state["question"],
                st.session_state["sql"],
                st.session_state["result"],
                st.session_state["analysis"],
                st.session_state["figure"]
            )

            st.download_button(
                label="📄 Download Report as PDF",
                data=pdf_data,
                file_name="SageCopilot_Report.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        except Exception as error:

            st.error(
                f"Unable to generate PDF report: {error}"
            )

# --------------------------------------------------
# 13. FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "SageCopilot | Autonomous Data Science Assistant"
)
