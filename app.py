import streamlit as st

from data import load_data
from filter import apply_filters
from processing import clean_data

st.set_page_config(page_title="Analysis Dashboard", layout="wide")
st.title("📊 Analysis Dashboard")


@st.cache_data
def get_data():
    return clean_data(load_data())


try:
    df = get_data()
except FileNotFoundError as e:
    st.error(str(e))
    st.stop()

# ---------- Sidebar filters ----------
st.sidebar.header("Filters")

regions = st.sidebar.multiselect("WHO region", sorted(df["WHO_region"].unique()))

# Only show countries from the selected regions
country_source = df[df["WHO_region"].isin(regions)] if regions else df
countries = st.sidebar.multiselect(
    "Country", sorted(country_source["Country"].unique())
)

min_date = df["Date_reported"].min().date()
max_date = df["Date_reported"].max().date()
dates = st.sidebar.date_input(
    "Date range", (min_date, max_date), min_value=min_date, max_value=max_date
)

# While picking a range, only the first date is selected at first
if len(dates) != 2:
    st.info("Select an end date too.")
    st.stop()

filtered_df = apply_filters(df, regions, countries, dates[0], dates[1])

if filtered_df.empty:
    st.warning("No data matches these filters.")
    st.stop()

# ---------- Output ----------
col1, col2 = st.columns(2)
col1.metric("Rows", f"{len(filtered_df):,}")
col2.metric("Countries", filtered_df["Country"].nunique())

st.subheader("Filtered Data")
st.dataframe(filtered_df, width="stretch")
