# Save this code as app.py
import streamlit as st
import qrcode
from PIL import Image
from io import BytesIO
import random
import string
import base64

def generate_random_password(length=8):
    """Generate a random password for the Wi-Fi."""
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for i in range(length))

def create_bill_and_qr(order, price, wifi_time):
    """Generates the bill and QR code image."""
    st.subheader(f"✅ Your Order: {order}")
    st.write("---")

    # Display bill details
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"**Item:** {order}")
        st.markdown(f"**Price:** ₹{price}")
    with col2:
        st.markdown(f"**Wi-Fi Time:** {wifi_time}")
        # Display the QR code image
        st.markdown("---")

    # Simulate Wi-Fi credentials
    wifi_ssid = "SmartBill-WiFi"
    wifi_password = generate_random_password()

    # QR code data format (for a real-world scenario)
    # This is a standard format for Wi-Fi QR codes
    qr_data = f"WIFI:S:{wifi_ssid};T:WPA;P:{wifi_password};;"

    # Generate QR code
    qr_img = qrcode.make(qr_data)
    
    # Save QR code to a BytesIO object for Streamlit
    buf = BytesIO()
    qr_img.save(buf, format="PNG")
    
    st.image(buf, caption="Scan this QR for Wi-Fi access", width=250)
    
    # Optional: Display the password for manual entry
    st.markdown(f"**Or enter manually:**")
    st.code(f"SSID: {wifi_ssid}\nPassword: {wifi_password}")
    
    st.markdown("<p style='text-align: center; color: grey;'>Thank you for your purchase!</p>", unsafe_allow_html=True)
    

st.set_page_config(page_title="SmartBill Wi-Fi Demo", layout="centered")

st.title("SmartBill Wi-Fi Prototype")
st.markdown("Choose an order to get your purchase-linked Wi-Fi access pass.")

st.markdown("---")

# Use columns to lay out the order buttons
col_coffee, col_breakfast, col_lunch = st.columns(3)

with col_coffee:
    if st.button("☕ Coffee (₹50)"):
        create_bill_and_qr("Coffee", 50, "30 minutes")

with col_breakfast:
    if st.button("🍳 Breakfast (₹150)"):
        create_bill_and_qr("Breakfast", 150, "1 hour")
        
with col_lunch:
    if st.button("🍲 Lunch (₹300)"):
        create_bill_and_qr("Lunch", 300, "2 hours")