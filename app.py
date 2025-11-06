import streamlit as st

# Sidebar untuk navigasi
page = st.sidebar.selectbox("Pilih Halaman", ["Home", "About"])

# Halaman Home
if page == "Home":
    st.title("🏠 Home")
    st.write("Selamat datang di halaman Home!")

# Halaman About
elif page == "About":
    st.title("ℹ️ About")
    st.write("Ini adalah halaman About.")
