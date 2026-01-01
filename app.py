import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly. graph_objects as go
from datetime import datetime, timedelta

# Konfigurasi halaman
st.set_page_config(
    page_title="Dashboard Analysis Zomato Food Delivery",
    page_icon="📉",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Fungsi load data
@st.cache_data
def load_data():
    return pd.read_excel("dataset/Zomato Dataset Preprocessing.xlsx")

# Load data penjualan
df=load_data()
df.columns = df.columns.str.lower().str.replace(' ', '_') # ubah jadi lower case

# Judul dashboard
st.title("Dashboard Analysis Zomato Food Delivery")
st.markdown("Analasis ini memberikan informasi **waktu pengiriman**, **performa penjualan**")

st.sidebar.header("Filter & Navigasi")
pilihan_halaman = st.sidebar.radio(
    "Pilihan Halaman:",
    ("Overview Dashboard")
)

# Filter (yang akan muncul hanya di halaman Overview Dashboard)
if pilihan_halaman == "Overview Dashboard":
    st.sidebar.markdown("### Filter Data Dashboard")

    # Filter tanggal
    min_date = df['order_date'].min().date()
    max_date = df['order_date'].max().date()

    date_order = st.sidebar.date_input(
        "Pilih Order Date:",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    if len(date_order) == 2:
        start_date_filter = pd.to_datetime(date_order[0])
        end_date_filter = pd.to_datetime(date_order[1])

        filtered_df = df[(df['order_date'] >= start_date_filter) & 
                               (df['order_date'] <= end_date_filter)]
    else:
        filtered_df = df
    
    # Filter berdasarkan city
    selected_cites=st.sidebar.multiselect(
        "Pilih city:",
        options=df['city'].unique().tolist(),
        default=df["city"].unique().tolist()
    )
    filtered_df=filtered_df[filtered_df["city"].isin(selected_cites)]

       # Filter berdasarkan type_of_order
    selected_type_order=st.sidebar.multiselect(
        "Pilih type_of_order:",
        options=df['type_of_order'].unique().tolist(),
        default=df["type_of_order"].unique().tolist()
    )
    filtered_df=filtered_df[filtered_df["type_of_order"].isin(selected_type_order)]

       # Filter berdasarkan festival
    selected_festival=st.sidebar.multiselect(
        "Pilih festival:",
        options=df['festival'].unique().tolist(),
        default=df["festival"].unique().tolist()
    )
    filtered_df=filtered_df[filtered_df["festival"].isin(selected_festival)]

    # Konten halaman utama 
if pilihan_halaman == "Overview Dashboard":
    # Metrics utama
    st.subheader("Ringkasan Performa Penjualan")

    col1, col2, col3 = st.columns([1, 1, 1])

    total_orders = filtered_df['id'].nunique()
    avg_time_delivery= filtered_df['time_taken_(min)'].median()
    avg_rating_deliveries = filtered_df['delivery_person_ratings'].median()
    
    with col1:
        st.metric(label="**Total Deliveries**", value=f"Rp {total_orders:,}")
    with col2:
        st.metric(label="**Delivery Ratings**", value=f"{avg_rating_deliveries:}")
    with col3:
        st.metric(label="**Delivery Time**", value=f"{avg_time_delivery:}")

     # Membuat tab 1, tab 2, tab 3
    tab1, tab2, tab3, tab4 = st.tabs(["Road Traffic Density", "Weather Condition", "Type of Vehicle", "Vehicle Condition"])

    with tab1:
        st.write("#### Time Taken by Road Traffic Density")

        time_by_traffic = filtered_df.groupby(
            'road_traffic_density'
            )['time_taken_(min)'].median().reset_index()
        
        fig_traffic = px.bar(
            time_by_traffic,
            x='road_traffic_density',
            y='time_taken_(min)',
            color='road_traffic_density'
        )
        # Menampilkan bar chart
        st.plotly_chart(fig_traffic, use_container_width=True)

    with tab2:
        st.write("#### Time Taken by Weather Condition")

        time_by_weather = filtered_df.groupby(
            'weather_conditions'
        )['time_taken_(min)'].median().reset_index()

        fig_weather = px.bar(
            time_by_weather,
            x='weather_conditions',
            y='time_taken_(min)',
            color='weather_conditions'
        )
        st.plotly_chart(fig_weather, use_container_width=True)
    
    with tab3:
        st.write("#### Time Taken by Type of Vehicle")

        time_by_type = filtered_df.groupby(
            'type_of_vehicle'
        )['time_taken_(min)'].median().reset_index()

        fig_type = px.bar(
            time_by_type,
            x='type_of_vehicle',
            y='time_taken_(min)',
            color='type_of_vehicle'
        )
        st.plotly_chart(fig_type, use_container_width=True)

    with tab4:
        st.write("#### Time Taken by Vehicle Condition")

        time_by_condition = filtered_df.groupby(
            'vehicle_condition'
        )['time_taken_(min)'].median().reset_index()

        fig_condition = px.bar(
            time_by_condition,
            x='vehicle_condition',
            y='time_taken_(min)',
            color='vehicle_condition'
        )
        st.plotly_chart(fig_condition, use_container_width=True)
