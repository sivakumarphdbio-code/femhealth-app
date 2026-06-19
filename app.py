import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

# App page config (gives a mobile layout look)
st.set_page_config(page_title="FemHealth AI", page_icon="🩸", layout="centered")

# Main titles
st.title("🩸 FemHealth AI")
st.subheader("Adolescent Menstrual & Anemia Tracker")
st.warning("⚠️ Educational tool only. Not a substitute for professional medical advice.")

# Create the user tabs
tab1, tab2, tab3 = st.tabs(["📊 Cycle Tracker", "🤖 AI Risk Check", "🥗 Iron Foods"])

# --- TAB 1: CYCLE TRACKER ---
with tab1:
    st.header("Period Logger")
    
    last_period = st.date_input("When did your last period start?", datetime.now())
    cycle_length = st.slider("Average cycle length (days):", 21, 45, 28)
    flow = st.selectbox("Flow Intensity Today:", ["Light", "Medium", "Heavy"])
    
    # Core mathematical prediction logic
    next_period = last_period + timedelta(days=cycle_length)
    st.metric(label="Predicted Next Period Start:", value=next_period.strftime("%B %d, %Y"))
    
    if flow == "Heavy":
        st.info("💡 Regular heavy periods can cause a loss of iron. Track your daily fatigue levels carefully!")

# --- TAB 2: ANEMIA RISK CHECK ---
with tab2:
    st.header("Symptom Risk Calculator")
    st.write("Select any symptoms you have been experiencing lately:")
    
    fatigue = st.checkbox("I feel constantly tired or weak")
    dizziness = st.checkbox("I frequently feel dizzy or lightheaded")
    pale = st.checkbox("My skin or inner eyelids look unusually pale")
    
    # Assessment scoring logic
    score = 0
    if fatigue: score += 3
    if dizziness: score += 2
    if pale: score += 3
    
    st.subheader("Your Assessment")
    if score >= 5:
        st.error(f"🔴 High Risk Signs (Score: {score}/8)")
        st.write("Your logged symptoms closely match signs of iron deficiency anemia. Consider consulting a doctor for a simple blood check.")
    elif 1 <= score < 5:
        st.warning(f"🟡 Mild Risk Signs (Score: {score}/8)")
        st.write("You are showing minor symptoms. Try to focus on restful sleep and adding iron-rich foods to your meals.")
    else:
        st.success("🟢 Low Risk (Score: 0/8)")
        st.write("Your energy levels and symptoms look completely healthy right now!")

# --- TAB 3: NUTRITION PLANNER ---
with tab3:
    st.header("Dietary Iron Planner")
    diet = st.radio("Your diet preference:", ["Vegetarian", "Non-Vegetarian"])
    
    st.write("### Recommended Meals to Boost Iron:")
    if diet == "Vegetarian":
        st.markdown("- **Spinach & Lentils:** Fantastic source of plant-based iron.\n- **Citrus Fruits:** Oranges and lemons significantly help your body absorb plant iron!\n- **Nuts & Seeds:** Pumpkin seeds and almonds make excellent healthy snacks.")
    else:
        st.markdown("- **Lean Meats & Fish:** High in heme iron, which is very easily absorbed by your body.\n- **Eggs:** A great protein and blood-health breakfast choice.\n- **Dark Leafy Greens:** Always a great side pair with lunch or dinner.")
        st.markdown("👉 [Click Here to Open Your QR Code Image](https://qrserver.com)")
st.markdown("### 💬 Gemini's Health Analysis:")
                    st.write(response.text)
                    
                except Exception as e:
                    st.error(f"Failed to connect to Gemini. Error details: {e}")

# PASTE YOUR NEW LINK HERE ON THE VERY LAST LINE:
st.markdown("[Click Here to Open Your QR Code Image](https://qrserver.com)")
