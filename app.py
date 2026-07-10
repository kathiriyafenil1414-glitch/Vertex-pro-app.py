import streamlit as st
import pandas as pd
from datetime import datetime
import json
import re

# Page Config
st.set_page_config(page_title="Order Mantra ERP", layout="wide", page_icon="🛍️")

# Styling
st.markdown("""
    <style>
    .main-title { font-size:32px; font-weight: bold; color: #1E3A8A; text-align: center; }
    .section-title { font-size:20px; font-weight: bold; color: #1E3A8A; margin-top: 20px; border-bottom: 2px solid #ddd; }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🛍️ Order Mantra ERP Pro</div>', unsafe_allow_html=True)

# Session State
if 'product_matrix' not in st.session_state:
    st.session_state.product_matrix = {
        'Flask': {'cost': 170.0, 'stock': 100, 'gst_rate': 12.0},
        'Dicer': {'cost': 100.0, 'stock': 150, 'gst_rate': 18.0}
    }
if 'purchase_bills' not in st.session_state: st.session_state.purchase_bills = []

# Sidebar
st.sidebar.header("⚙️ Configuration")
with st.sidebar.expander("➕ Add Product"):
    with st.form("prod_form"):
        name = st.text_input("Product Name")
        cost = st.number_input("Unit Cost", value=150.0)
        gst = st.selectbox("GST (%)", [5.0, 12.0, 18.0])
        if st.form_submit_button("Save"):
            st.session_state.product_matrix[name] = {'cost': cost, 'stock': 50, 'gst_rate': gst}
            st.success("Saved!")

# Data Upload
st.markdown("### 📂 Upload Order Data")
f_orders = st.file_uploader("Upload CSV/Excel", type=["csv", "xlsx"])

if f_orders:
    df = pd.read_csv(f_orders) if f_orders.name.endswith('.csv') else pd.read_excel(f_orders)
    
    # Tabs
    t1, t2, t3, t4, t5, t6, t7 = st.tabs(["📊 GST Summary", "📦 Inventory", "🎒 Polybags", "🛒 Purchase", "🚨 Alerts", "🔍 Search", "🔐 Backup"])
    
    with t1:
        st.markdown('<div class="section-title">📊 GST Summary</div>', unsafe_allow_html=True)
        st.write("Financial insights will be processed here.")
        
    with t2:
        st.markdown('<div class="section-title">📦 Inventory Management</div>', unsafe_allow_html=True)
        st.dataframe(pd.DataFrame.from_dict(st.session_state.product_matrix, orient='index'), use_container_width=True)
        
    with t4:
        st.markdown('<div class="section-title">🛒 Purchase Ledger</div>', unsafe_allow_html=True)
        st.dataframe(pd.DataFrame(st.session_state.purchase_bills), use_container_width=True)
        
    with t6:
        st.markdown('<div class="section-title">🔍 Search Orders</div>', unsafe_allow_html=True)
        query = st.text_input("Search ID:")
        res = df[df.astype(str).apply(lambda x: x.str.contains(query, case=False)).any(axis=1)] if query else df
        st.dataframe(res, use_container_width=True)
        st.download_button("📥 Download Report", data=res.to_csv(index=False), file_name="Report.csv")

    with t7:
        st.markdown('<div class="section-title">🔐 Data Backup</div>', unsafe_allow_html=True)
        backup = {'matrix': st.session_state.product_matrix, 'bills': st.session_state.purchase_bills}
        st.download_button("📥 Download Backup JSON", data=json.dumps(backup), file_name="backup.json")
else:
    st.info("👋 Please upload your Order file to get started!")

