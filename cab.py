import streamlit as st
import qrcode
from io import BytesIO
import uuid
from PIL import Image
from gtts import gTTS
import base64

# QR GENERATION FUNCTION

def generate_qr(data):
    qr = qrcode.QRCode(version=1,box_size=10,border=4)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black",back_color="white")
    return img

#streamlit ui

st.title("METRO TICKET & CAB BOOKING SYSTEM")
stations = {"Ameerpet","miyapur","lb nagar","kphb","jntu","Raydurg"}
locations = {"Mindspace","kompally","maisammaguda"}
name=st.text_input("Passenger name")
source=st.selectbox("Source Station",stations)
destination=st.selectbox("Destination Station",stations)
no_tickets=st.number_input("Number of tickets",min_value=1,max_value=10,value=1)
price_per_ticket=30
total_amount=no_tickets * price_per_ticket
st.info(f" Total Amount:${total_amount}")
st.title("Do you need a cab?")

if st.button("YES"):
    charge=(50*no_tickets)+total_amount
    if source == destination:
        st.error("Source and Destination cannot be the same.")
    else:
        booking_id = str(uuid.uuid4())[:8]

        qr_data = (
            f"Booking ID: {booking_id}\n"
            f"Name: {name}\n"
            f"From: {source}\n"
            f"To: {destination}\n"
            f"Tickets: {no_tickets}\n"
            f"Amount: {charge}\n"
                
        )

        qr_img = generate_qr(qr_data)
        buf = BytesIO()
        qr_img.save(buf, format="PNG")

        st. success (" Ticket & CAB Booked Successfully!")
        st.write(" Ticket Details")
        st.write(f"Booking ID: {booking_id}")
        st.write(f"Passenger:{name}")
        st.write(f"From:{source}")
        st.write(f"To:{destination}")
        st.write(f"Tickets:{no_tickets}")
        st.write(f"Amount Paid:{charge}")

        st.image(buf.getvalue(), width=250)
else:
    

    if st.button("No"):
        if name.strip()== "":
            st. error ("Please enter passenger name.")
        elif source == destination:
            st. error (" Source and Destination cannot be the same")
        else:
            # Generate booking ID
            booking_id =str(uuid. uuid4()) [:8]
            qr_data = (
                f"BookingID: {booking_id}\n"
                f"Name: {name}\nFrom: {source}\n To: {destination}\n Tickets:{no_tickets}"
                )

            qr_img=generate_qr(qr_data)
    
            buf= BytesIO()
            qr_img.save (buf, format="PNG")
            qr_bytes = buf.getvalue()

            st. success (" Ticket Booked Successfully!")
            st.write(" Ticket Details")
            st.write(f"Booking ID: {booking_id}")
            st.write(f"Passenger:{name}")
            st.write(f"From:{source}")
            st.write(f"To:{destination}")
            st.write(f"Tickets:{no_tickets}")
            st.write(f"Amount Paid:{total_amount}")
            st.image(buf.getvalue(), width=250)

