import streamlit as st


def status_report():
    st.subheader("Lisa – Campus Visit Coordinator")
    st.markdown("**Role:** Planning and executing official and unofficial campus visits for recruits.")

    st.markdown("**This Week's Activity:**")
    st.markdown("""
- Coordinated 3 official visits scheduled for next month
- Arranged hosting assignments for current players
- Prepared campus tour itineraries and facility walk-through schedules
""")

    col1, col2, col3 = st.columns(3)
    col1.metric("Visits Scheduled", "3")
    col2.metric("Host Players Assigned", "6")
    col3.metric("Itineraries Completed", "3")

    st.markdown("**Next Steps:** Confirm travel arrangements with prospect families; brief coaching staff on visit schedules.")
