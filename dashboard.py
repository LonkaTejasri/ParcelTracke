
import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="ParcelTrack Dashboard",
    page_icon="📦",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000"

st.title("📦 ParcelTrack")
st.subheader("Shipment Tracking Dashboard")

st.write("Track and manage your shipments easily.")

# Shipment Statistics
st.header("📊 Shipment Statistics")

try:
    response = requests.get(f"{API_URL}/shipments")

    if response.status_code == 200:
        shipments = response.json()

        total = len(shipments)
        created = sum(s["status"] == "Order Created" for s in shipments)
        shipped = sum(s["status"] == "Shipped" for s in shipments)
        in_transit = sum(s["status"] == "In Transit" for s in shipments)
        delivered = sum(s["status"] == "Delivered" for s in shipments)

        col1, col2, col3, col4, col5 = st.columns(5)

        col1.metric("Total Shipments", total)
        col2.metric("Order Created", created)
        col3.metric("Shipped", shipped)
        col4.metric("In Transit", in_transit)
        col5.metric("Delivered", delivered)

    else:
        st.error("Unable to load shipment statistics.")

except requests.exceptions.ConnectionError:
    st.error("Start the FastAPI server first.")

st.divider()


st.divider()

# Shipment tracking
st.header("🔍 Track Your Shipment")

tracking_id = st.text_input(
    "Enter your tracking ID",
    placeholder="Example: PT3B67D290"
)

if st.button("Track Shipment"):
    if tracking_id.strip():
        try:
            response = requests.get(
                f"{API_URL}/shipments/{tracking_id.strip()}"
            )

            if response.status_code == 200:
                shipment = response.json()

                st.success("Shipment found!")

                col1, col2, col3 = st.columns(3)

                col1.metric("Customer", shipment["customer_name"])
                col2.metric("Destination", shipment["destination"])
                col3.metric("Current Status", shipment["status"])

                st.write("**Tracking ID:**", shipment["tracking_id"])
                st.write("**Package:**", shipment["package_description"])

                st.subheader("Shipment History")

                for status in shipment["history"]:
                    st.write("✅", status)

            else:
                st.error("Shipment not found. Check your tracking ID.")

        except requests.exceptions.ConnectionError:
            st.error("Cannot connect to ParcelTrack API. Start your FastAPI server first.")
    else:
        st.warning("Please enter a tracking ID.")

st.divider()

# Create shipment
st.header("➕ Create New Shipment")

with st.form("shipment_form"):
    customer_name = st.text_input("Customer Name")
    destination = st.text_input("Destination")
    package_description = st.text_input("Package Description")

    submitted = st.form_submit_button("Create Shipment")

    if submitted:
        if customer_name and destination and package_description:
            try:
                response = requests.post(
                    f"{API_URL}/shipments",
                    json={
                        "customer_name": customer_name,
                        "destination": destination,
                        "package_description": package_description
                    }
                )

                if response.status_code == 200:
                    result = response.json()

                    st.success("Shipment created successfully!")

                    st.write("**Your Tracking ID:**", result["tracking_id"])
                    st.write("**Status:**", result["status"])

                else:
                    st.error("Unable to create shipment.")

            except requests.exceptions.ConnectionError:
                st.error("Cannot connect to ParcelTrack API. Start your FastAPI server first.")
        else:
            st.warning("Please fill in all fields.")



# All Shipments Table
st.header("📋 All Shipments")

try:
    response = requests.get(f"{API_URL}/shipments")

    if response.status_code == 200:
        shipments = response.json()

        if shipments:
            st.dataframe(
                [
                    {
                        "Tracking ID": s["tracking_id"],
                        "Customer": s["customer_name"],
                        "Destination": s["destination"],
                        "Package": s["package_description"],
                        "Status": s["status"]
                    }
                    for s in shipments
                ],
                use_container_width=True
            )
        else:
            st.info("No shipments available.")

    else:
        st.error("Unable to load shipments.")

except requests.exceptions.ConnectionError:
    st.error("Unable to connect to ParcelTrack API.")

# Update Shipment Status
st.divider()
st.header("🚚 Update Shipment Status")

with st.form("update_status_form"):
    update_tracking_id = st.text_input("Enter Tracking ID")

    new_status = st.selectbox(
        "Select New Status",
        [
            "Shipped",
            "In Transit",
            "Out for Delivery",
            "Delivered"
        ]
    )

    update_button = st.form_submit_button("Update Status")

    if update_button:
        if update_tracking_id.strip():
            try:
                response = requests.put(
                    f"{API_URL}/shipments/{update_tracking_id.strip()}/status",
                    json={"status": new_status}
                )

                if response.status_code == 200:
                    st.success("Shipment status updated successfully!")
                    st.json(response.json())
                else:
                    st.error("Shipment not found or update failed.")

            except requests.exceptions.ConnectionError:
                st.error("Cannot connect to ParcelTrack API.")
        else:
            st.warning("Please enter a tracking ID.")
