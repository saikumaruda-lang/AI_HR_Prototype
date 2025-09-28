import streamlit as st

st.title("AI People & Culture Assistant")

employee_name = st.text_input("Employee Name")
role = st.selectbox("Role", ["Delivery", "Operations", "Tech", "Support"])
feedback = st.text_area("Enter performance notes or activity summary")

if st.button("Generate AI Summary"):
    st.write("Generating AI Summary...")
    # Paste ChatGPT output here
    ai_output = """
**Performance Summary**:
- Excellent punctuality and task completion.
- Needs to communicate more with team members proactively.

**Work-Life Tips**:
- Take 5-min breaks after every hour of work.
- Prioritize tasks by importance.
- Keep a short daily reflection at the end of the day.

**Culture Alignment**:
- 9/10 - shows ownership and teamwork.
"""
    st.markdown(ai_output)
