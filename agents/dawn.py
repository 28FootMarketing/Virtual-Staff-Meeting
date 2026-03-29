import streamlit as st


def status_report():
    st.subheader("Dawn – Strategy & Roster Needs Analyst")
    st.markdown("**Role:** Aligning recruiting targets with team positional needs and long-term roster strategy.")

    st.markdown("**This Week's Activity:**")
    st.markdown("""
- Updated roster depth chart and identified 2 critical position needs
- Created priority recruiting board sorted by position and graduation year
- Reviewed competitor signing class reports for 5 programs
""")

    col1, col2, col3 = st.columns(3)
    col1.metric("Roster Gaps Identified", "2")
    col2.metric("Board Positions Ranked", "18")
    col3.metric("Programs Analyzed", "5")

    st.markdown("**Next Steps:** Present updated recruiting board at next staff meeting; align target list with coaching priorities for the spring evaluation period.")
