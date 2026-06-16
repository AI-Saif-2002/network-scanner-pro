import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from core.network_stats import (
    get_hostname,
    get_local_ip,
    get_public_ip,
    get_network_speed,
    get_active_interfaces
)
from core.device_scanner import scan_devices
from core.ping_monitor import ping_host, check_targets
from core.connection_monitor import get_active_connections


st.set_page_config(
    page_title="NetWatch Pro",
    page_icon="🌐",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #0f172a;
    color: white;
}
.block-container {
    padding-top: 2rem;
}
.card {
    background: #111827;
    padding: 20px;
    border-radius: 18px;
    border: 1px solid #1f2937;
}
h1, h2, h3 {
    color: white;
}
</style>
""", unsafe_allow_html=True)


st.sidebar.title("🌐 NetWatch Pro")
page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Interfaces", "Connections", "Ping Monitor", "Devices"]
)


if page == "Dashboard":
    st.title("🌐 Network Monitoring Dashboard")

    speed = get_network_speed()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Hostname", get_hostname())
    col2.metric("Local IP", get_local_ip())
    col3.metric("Public IP", get_public_ip())
    col4.metric(
        "Internet",
        "Online" if ping_host() else "Offline"
    )

    st.divider()

    col5, col6, col7, col8 = st.columns(4)

    col5.metric("Download Speed", f"{speed['download_kbps']} KB/s")
    col6.metric("Upload Speed", f"{speed['upload_kbps']} KB/s")
    col7.metric("Total Download", f"{speed['total_recv_mb']} MB")
    col8.metric("Total Upload", f"{speed['total_sent_mb']} MB")

    st.subheader("Live Network Speed")

    fig = go.Figure()
    fig.add_bar(
        x=["Download KB/s", "Upload KB/s"],
        y=[speed["download_kbps"], speed["upload_kbps"]]
    )

    fig.update_layout(
        height=400,
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)


elif page == "Interfaces":
    st.title("🖥️ Network Interfaces")

    interfaces = get_active_interfaces()

    if interfaces:
        df = pd.DataFrame(interfaces)
        st.dataframe(df, use_container_width=True)
    else:
        st.warning("No active interface found.")


elif page == "Connections":
    st.title("🔗 Active Windows Connections")

    connections = get_active_connections()

    if connections:
        df = pd.DataFrame(connections)
        st.dataframe(df, use_container_width=True)
    else:
        st.warning("No active connections found.")


elif page == "Ping Monitor":
    st.title("📡 Ping Monitor")

    results = check_targets()
    df = pd.DataFrame(results)

    st.dataframe(df, use_container_width=True)

    for item in results:
        if item["status"] == "Online":
            st.success(f"{item['target']} is Online")
        else:
            st.error(f"{item['target']} is Offline")
elif page == "Devices":
    st.title("📱 Connected Devices Scanner")

    st.info("Scan your local Wi-Fi/LAN network for connected devices.")

    col1, col2 = st.columns(2)

    with col1:
        start_ip = st.number_input("Start IP", min_value=1, max_value=254, value=1)

    with col2:
        end_ip = st.number_input("End IP", min_value=1, max_value=254, value=254)

    if st.button("🔍 Scan Network"):
        with st.spinner("Scanning network devices..."):
            devices = scan_devices(start_ip, end_ip)

        if devices:
            df = pd.DataFrame(devices)
            st.success(f"{len(devices)} device(s) found.")
            st.dataframe(df, use_container_width=True)
        else:
            st.warning("No devices found.")