import streamlit as st
import pandas as pd

# =====================================================
# SESSION 2 - UI COMPONENTS & INPUTS
# =====================================================

st.set_page_config(
    page_title="College Fest Booking Desk",
    page_icon="🎉"
)

st.title("🎉 Royal College Fest Booking Desk")

# -----------------------------
# Sidebar Inputs (Task 3)
# -----------------------------

name = st.sidebar.text_input(
    "Visitor Name"
)

event = st.sidebar.selectbox(
    "Select Event",
    [
        "Dance Night",
        "Hackathon",
        "Quiz League",
        "Open Mic"
    ]
)

tickets = st.sidebar.number_input(
    "Number of Tickets",
    min_value=1,
    max_value=10,
    value=1
)

visitor_type = st.sidebar.radio(
    "Visitor Type",
    ["Student", "Guest"]
)

coupons = st.sidebar.slider(
    "Food Coupons",
    min_value=0,
    max_value=5,
    value=0
)

# -----------------------------
# Event Prices
# -----------------------------

prices = {
    "Dance Night": 300,
    "Hackathon": 200,
    "Quiz League": 100,
    "Open Mic": 150
}

ticket_amount = prices[event] * tickets

# Student Discount
if visitor_type == "Student":
    discount = ticket_amount * 0.10
else:
    discount = 0

coupon_amount = coupons * 40

final_total = (
    ticket_amount
    - discount
    + coupon_amount
)

# -----------------------------
# Task 1 Output
# -----------------------------

st.subheader("Booking Summary")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Ticket Amount",
    f"₹{ticket_amount:.0f}"
)

c2.metric(
    "Discount",
    f"₹{discount:.0f}"
)

c3.metric(
    "Coupon Amount",
    f"₹{coupon_amount:.0f}"
)

c4.metric(
    "Final Total",
    f"₹{final_total:.0f}"
)

# Check from assignment:
# Hackathon, 3 tickets, Student, 2 coupons
# 200*3 = 600
# Discount = 60
# Coupons = 80
# Final = 620

# -----------------------------
# Session State (Task 2)
# -----------------------------

if "bookings" not in st.session_state:
    st.session_state.bookings = []

if st.button("Add Booking"):

    if name.strip() != "":

        st.session_state.bookings.append({

            "Name": name,
            "Event": event,
            "Tickets": tickets,
            "Visitor Type": visitor_type,
            "Coupons": coupons,
            "Final Total": final_total
        })

        st.success(
            "Booking Added Successfully!"
        )

# -----------------------------
# Display Saved Bookings
# -----------------------------

st.subheader("Saved Bookings")

if len(st.session_state.bookings) > 0:

    bookings_df = pd.DataFrame(
        st.session_state.bookings
    )

    st.write(bookings_df)

    st.write(
        f"Total Bookings: {len(bookings_df)}"
    )

    grand_total = bookings_df[
        "Final Total"
    ].sum()

    st.write(
        f"Grand Total: ₹{grand_total:.0f}"
    )

else:
    st.info("No bookings added yet.")

# Footer

st.caption(
    "Built with Streamlit 🚀"
)
