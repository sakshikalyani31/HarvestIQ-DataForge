
import streamlit as st
import polars as pl
from pathlib import Path

st.set_page_config(
    page_title="HarvestIQ",
    page_icon="🌾",
    layout="wide"
)

st.title("🌾 HarvestIQ")
st.subheader("Agricultural Procurement Data Analytics")

st.write(
    "Compare purchase prices with mandi market prices "
    "and Minimum Support Prices (MSP)."
)

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "processed"

st.header("Purchase Data")

purchase_file = DATA_DIR / "cleaned_purchases.csv"

if purchase_file.exists():
    df = pl.read_csv(purchase_file)

    st.success("Purchase data loaded successfully!")

    st.metric("Total Records", df.height)

    st.dataframe(df.to_pandas(), use_container_width=True)

else:
    st.warning(
        "Cleaned purchase data not found. "
        "Please run the cleaning script first."
    )
