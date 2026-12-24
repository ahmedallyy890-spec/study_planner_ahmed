
import streamlit as st



st.sidebar.title("Settings")


with st.sidebar:

    name = st.text_input(label="Your name")

    study_hrs = st.slider(label="Study hours per day",
    value=5, min_value=1, max_value=12)


st.title("Study Planner")

st.subheader(f"Hello, {name}!")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Hours per week")
    st.write(study_hrs*7)


with col2:

    st.subheader("Hours per month")
    st.write(study_hrs*30)

if study_hrs >= 4:

    st.success("Great job! Keep it up.")

else:

    st.info("You must study more.")