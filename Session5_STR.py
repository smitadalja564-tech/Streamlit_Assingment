import streamlit as st

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

np.random.seed(42)
n = 1000

df = pd.DataFrame({
    "age_years": np.random.randint(1, 13, n),           # randint leaves out the upper bound
    "km_driven": np.random.randint(2000, 90001, n),
    "engine_cc": np.random.choice([100, 110, 125, 150, 200, 350], n),
    "owners": np.random.randint(1, 4, n),
})

df["price_inr"] = (
    90000
    + 280 * df["engine_cc"]
    - 4500 * df["age_years"]
    - 0.35 * df["km_driven"]
    - 3000 * (df["owners"] - 1)
    + np.random.normal(0, 4000, n)
)

features = ["age_years", "km_driven", "engine_cc", "owners"]
X = df[features]
y = df["price_inr"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestRegressor(n_estimators=100, max_depth=8, random_state=42)
model.fit(X_train, y_train)

pred = model.predict(X_test)
print("MAE:", round(mean_absolute_error(y_test, pred), 2))
print("R2:", round(r2_score(y_test, pred), 4))

joblib.dump(model, Path(__file__).parent / "two_wheeler_model.pkl")
print("Saved two_wheeler_model.pkl")


st.title("Used Two-Wheeler Price Estimator")

MODEL_PATH = Path(__file__).parent / "two_wheeler_model.pkl"
DEFAULT_INPUTS = {
    "age_years": 3,
    "km_driven": 15000,
    "engine_cc": 150,
    "owners": 1,
}


def clear_form():
    st.session_state.update(DEFAULT_INPUTS)


for key, value in DEFAULT_INPUTS.items():
    st.session_state.setdefault(key, value)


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
    age_years = st.number_input("Age (years)", min_value=1, max_value=12, key="age_years")
    km_driven = st.number_input("Kilometres driven", min_value=0, max_value=90000, step=500, key="km_driven")
    engine_cc = st.selectbox("Engine (cc)", [100, 110, 125, 150, 200, 350], key="engine_cc")
    owners = st.radio("Owners", [1, 2, 3], horizontal=True, key="owners")
    submitted = st.form_submit_button("Estimate price")

st.button("Clear form", on_click=clear_form)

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