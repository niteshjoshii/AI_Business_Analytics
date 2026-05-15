import streamlit as st

def create_kpi_card(title, value, growth=""):

    st.markdown(f"""

    <div style="
    background:#111827;
    padding:20px;
    border-radius:20px;
    text-align:center;
    border:1px solid rgba(255,255,255,0.1);
    box-shadow:0px 4px 20px rgba(0,0,0,0.3);
    margin-bottom:10px;
    ">

    <h3 style="
    color:#cbd5e1;
    margin-bottom:10px;
    ">
    {title}
    </h3>

    <h1 style="
    color:white;
    font-size:36px;
    ">
    {value}
    </h1>

    <p style="
    color:#22c55e;
    ">
    {growth}
    </p>

    </div>

    """, unsafe_allow_html=True)