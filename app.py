import streamlit as st
import pandas as pd
from database import (
    add_user,
    login_user
)
# -----------------------------------
# LOAD CSS
# -----------------------------------

with open("styles.css") as f:

    st.markdown(

        f"<style>{f.read()}</style>",

        unsafe_allow_html=True
    )
# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(

    page_title="AI Business Analytics",

    page_icon="logo.jpeg",

    layout="wide",

    initial_sidebar_state="expanded"
)
# -----------------------------------
# CUSTOM CSS
# -----------------------------------

st.markdown(
    """
    <style>

    /* MAIN APP */

    .stApp {

        background-color: #0B1120;
    }

    /* SIDEBAR */

    section[data-testid="stSidebar"] {

        background-color: #111827;

        border-right: 1px solid #1F2937;
    }

    /* SIDEBAR TEXT */

    section[data-testid="stSidebar"] * {

        color: #F9FAFB;
    }

    /* FILE UPLOADER */

    [data-testid="stFileUploader"] {

        background-color: #111827;

        border: 1px solid #1F2937;

        padding: 14px;

        border-radius: 10px;
    }

    /* METRIC CARDS */

    [data-testid="metric-container"] {

        background-color: #111827;

        border: 1px solid #1F2937;

        padding: 18px;

        border-radius: 12px;
    }

    /* BUTTONS */

    .stButton > button {

        background-color: #2563EB;

        color: white;

        border: none;

        border-radius: 10px;

        padding: 0.5rem 1rem;

        font-weight: 500;
    }

    .stButton > button:hover {

        background-color: #1D4ED8;
    }

    /* INPUT BOXES */

    .stTextInput input,
    .stSelectbox div[data-baseweb="select"] {

        background-color: #111827;

        color: white;

        border: 1px solid #1F2937;

        border-radius: 10px;
    }

    /* HEADINGS */

    h1, h2, h3 {

        color: #F9FAFB;

        font-weight: 600;
    }

    /* REMOVE STREAMLIT TOP SPACE */

    .block-container {

        padding-top: 2rem;
    }

    </style>
    """,

    unsafe_allow_html=True
)
# -----------------------------------
# SESSION STATE
# -----------------------------------

if "logged_in" not in st.session_state:

    st.session_state["logged_in"] = False
    # -----------------------------------
# AUTHENTICATION
# -----------------------------------

if not st.session_state["logged_in"]:

    st.title("Login")

    auth_mode = st.selectbox(

        "Select Option",

        ["Login", "Signup"]

    )

    username = st.text_input(
        "Username"
    )

    password = st.text_input(
        "Password",
        type="password"
    )

    # -----------------------------------
    # SIGNUP
    # -----------------------------------

    if auth_mode == "Signup":

        if st.button("Create Account"):

            success = add_user(
                username,
                password
            )

            if success:

                st.success(
                    "Account created successfully."
                )

            else:

                st.error(
                    "Username already exists."
                )

    # -----------------------------------
    # LOGIN
    # -----------------------------------

    if auth_mode == "Login":

        if st.button("Login"):

            user = login_user(
                username,
                password
            )

            if user:

                st.session_state["logged_in"] = True

                st.session_state["username"] = username

                st.rerun()

            else:

                st.error(
                    "Invalid username or password."
                )

    st.stop()
# -----------------------------------
# SIDEBAR
# -----------------------------------

with st.sidebar:

    st.markdown(
        """

        # Dashboard

        ### Professional Business Analytics Platform

        """
    )

    st.markdown("---")

    # -----------------------------------
    # FILE UPLOADER
    # -----------------------------------

    uploaded_file = st.file_uploader(

        " Upload Dataset",

        type=["csv", "xlsx"]

    )
    # -----------------------------------
     # LOGOUT BUTTON
# -----------------------------------

    if st.button("Logout"):
        st.session_state["logged_in"] = False
        st.rerun()
    # -----------------------------------
    # LOAD DATA
    # -----------------------------------

    if uploaded_file is not None:

        # CSV FILE
        if uploaded_file.name.endswith(".csv"):

            separators = [",", ";", "\t", "|"]

            df = None

            for sep in separators:

                try:

                    uploaded_file.seek(0)

                    temp_df = pd.read_csv(
                        uploaded_file,
                        sep=sep
                    )

                    # Proper columns check
                    if len(temp_df.columns) > 1:

                        df = temp_df
                        break

                except:
                    pass

        # EXCEL FILE
        else:

            df = pd.read_excel(uploaded_file)

        # SAVE DATASET
        st.session_state["df"] = df

        st.success(
            " Dataset Uploaded Successfully"
        )

# -----------------------------------
# HOME PAGE
# -----------------------------------

st.title(" AI Business Intelligence Platform")

st.markdown("""

#  Professional AI Powered Analytics Dashboard

This platform provides:

* Automated EDA  
* Business Analytics  
* AI Forecasting  
* AI Assistant  
* PDF Reports  
* Smart Business Insights

""")

# -----------------------------------
# METRIC CARDS
# -----------------------------------

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Analytics Features",
        "20+"
    )

with col2:

    st.metric(
        "Supported Formats",
        "CSV / Excel"
    )

with col3:

    st.metric(
        "AI Modules",
        "5+"
    )

st.markdown("---")

# -----------------------------------
# DATASET PREVIEW
# -----------------------------------

if "df" in st.session_state:

    df = st.session_state["df"]

    st.success(
        " Dataset Loaded Successfully"
    )

    st.subheader(" Dataset Preview")

    st.dataframe(
        df.head(),
        use_container_width=True
    )

    # -----------------------------------
    # DATASET INFORMATION
    # -----------------------------------

    st.subheader(" Dataset Information")

    c1, c2, c3 = st.columns(3)

    with c1:

        st.metric(
            "Rows",
            df.shape[0]
        )

    with c2:

        st.metric(
            "Columns",
            df.shape[1]
        )

    with c3:

        st.metric(
            "Missing Values",
            df.isnull().sum().sum()
        )

else:

    st.info(
        " Upload a dataset from the sidebar to begin analysis."
    )