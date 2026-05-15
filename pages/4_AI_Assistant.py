import streamlit as st

from utils.query_engine import process_query

# -----------------------------------
# PAGE TITLE
# -----------------------------------

st.title("🤖 AI Data Analyst")

# -----------------------------------
# CHECK DATASET
# -----------------------------------

if "df" not in st.session_state:

    st.warning(
        "⚠️ Please upload dataset first."
    )

    st.stop()

# -----------------------------------
# LOAD DATA
# -----------------------------------

df = st.session_state["df"]

# -----------------------------------
# PAGE HEADER
# -----------------------------------

st.markdown("""

# Ask Questions About Your Dataset

Examples:

- Show top products by sales
- Show average revenue
- Show correlation
- Show sales trend

""")

# -----------------------------------
# USER INPUT
# -----------------------------------

query = st.text_input(
    "Enter your question"
)

# -----------------------------------
# PROCESS QUERY
# -----------------------------------

if st.button("Analyze Query"):

    if query.strip() == "":

        st.warning(
            "Please enter a query."
        )

    else:

        result = process_query(
            query,
            df
        )

        st.success(
            result["message"]
            if isinstance(
                result["message"],
                str
            )
            else "Analysis completed."
        )

        # SHOW TEXT RESPONSE
        if result["type"] == "text":

            st.write(
                result["message"]
            )

        # SHOW CHART RESPONSE
        elif result["type"] == "chart":

            if "data" in result:

                st.dataframe(
                    result["data"],
                    use_container_width=True
                )

            st.plotly_chart(

                result["figure"],

                use_container_width=True
            )