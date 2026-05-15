import pandas as pd
import streamlit as st

# -----------------------------------
# LOAD DATA FUNCTION
# -----------------------------------

def load_data(uploaded_file):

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

                if len(temp_df.columns) > 1:

                    df = temp_df
                    break

            except:
                pass

        return df

    else:

        return pd.read_excel(uploaded_file)