from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.title("Used Two-Wheeler Price Estimator")

MODEL_PATH = Path(__file__).parent / "two_wheeler_model.pkl"


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


try:
    model = load_model()
except FileNotFoundError:
    st.error("Model file not found. Run train_model.py first.")
    st.stop()


def inr(n):
    # Indian style commas, e.g. 113300 -> 1,13,300
    s = str(int(n))
    if len(s) <= 3:
        return s
    last3 = s[-3:]
    rest = s[:-3]
    parts = []
    while len(rest) > 2:
        parts.insert(0, rest[-2:])
        rest = rest[:-2]
    if rest:
        parts.insert(0, rest)
    return ",".join(parts + [last3])


with st.form("price_form"):
    age_years = st.number_input("Age (years)", min_value=1, max_value=12, value=3)
    km_driven = st.number_input("Kilometres driven", min_value=0, max_value=90000, value=15000, step=500)
    engine_cc = st.selectbox("Engine (cc)", [100, 110, 125, 150, 200, 350], index=3)
    owners = st.radio("Owners", [1, 2, 3], horizontal=True)
    submitted = st.form_submit_button("Estimate price")

if submitted:
    if age_years > 5 and km_driven < 5000:
        st.error("An old bike with so few kilometres looks wrong. Please check the age and km driven.")
    else:
        # same column order as in training
        X = pd.DataFrame(
            [[age_years, km_driven, engine_cc, owners]],
            columns=["age_years", "km_driven", "engine_cc", "owners"],
        )
        price = model.predict(X)[0]
        price = max(round(price / 100) * 100, 0)
        st.success("Estimated price: Rs " + inr(price))

        # likely range from the predictions of every tree in the forest
        tree_preds = np.array([tree.predict(X.to_numpy())[0] for tree in model.estimators_])
        low, high = np.percentile(tree_preds, [10, 90])
        low = max(round(low / 100) * 100, 0)
        high = max(round(high / 100) * 100, 0)
        st.write("Likely range: Rs " + inr(low) + " to Rs " + inr(high))
