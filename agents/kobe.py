import streamlit as st


def status_report():
    st.subheader("Kobe – Film & Analytics Coordinator")
    st.markdown("**Role:** Breaking down prospect film and generating performance analytics.")

    st.markdown("**This Week's Activity:**")
    st.markdown("""
- Completed film breakdowns for 8 prospects
- Built shot-chart analysis reports for 4 guards
- Shared analytics dashboard with coaching staff
""")

    col1, col2, col3 = st.columns(3)
    col1.metric("Film Reviews Completed", "8")
    col2.metric("Analytics Reports", "4")
    col3.metric("Highlight Reels Compiled", "5")

    st.markdown("**Next Steps:** Finalize comparative rankings for the top 10 board; prepare presentation for next coaching meeting.")
