import streamlit as st
import pickle as pkl
import pandas as pd

st.set_page_config(layout="wide")
st.title("IPL Win Predictor")

# Load assets
teams = pkl.load(open('team.pkl', 'rb'))
cities = pkl.load(open('city.pkl', 'rb'))
model = pkl.load(open('model.pkl', 'rb'))

# --- UI ---
col1, col2, col3 = st.columns(3)
with col1:
    batting_team = st.selectbox("Select the batting team", sorted(teams))
with col2:
    bowling_team = st.selectbox("Select the bowling team", sorted(teams))
with col3:
    selected_city = st.selectbox("Select the host city", sorted(cities))

target = st.number_input("Target Score", min_value=0, max_value=720, step=1)

col4, col5, col6 = st.columns(3)
with col4:
    score = st.number_input("Current Score", min_value=0, max_value=720, step=1)
with col5:
    overs = st.number_input("Overs Completed", min_value=0, max_value=20, step=1)
with col6:
    wickets_fell = st.number_input("Wickets Fallen", min_value=0, max_value=10, step=1)

# --- Prediction ---
if st.button("Predict Probabilities"):
    balls_left = 120 - (overs * 6)
    runs_left = target - score
    wickets_left = 10 - wickets_fell

    crr = score / overs if overs > 0 else 0
    rrr = (runs_left * 6) / balls_left if balls_left > 0 else 0

    input_df = pd.DataFrame({
        "batting_team": [batting_team],
        "bowling_team": [bowling_team],
        "city": [selected_city],
        "Score": [score],
        "Wickets": [wickets_left],
        "Remaining Balls": [balls_left],
        "target_left": [runs_left],
        "crr": [crr],
        "rrr": [rrr]
    })

    try:
        result = model.predict_proba(input_df)

        loss_prob = result[0][0]
        win_prob = result[0][1]

        st.success("Prediction Successful")
        st.header(f"{batting_team} Win Probability: {round(win_prob * 100)}%")
        st.header(f"{bowling_team} Win Probability: {round(loss_prob * 100)}%")

    except AttributeError as e:
        st.error("Model pipeline is incompatible with current scikit-learn version.")
        st.code(str(e))
        st.info(
            "Fix: install scikit-learn==1.3.0 OR retrain and resave the model "
            "using the current version."
        )
