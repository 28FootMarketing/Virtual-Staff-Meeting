import streamlit as st


def status_report():
    st.subheader("Jordan – Lead Scout")
    st.markdown("**Role:** Identifying and evaluating top recruiting targets nationally.")

    st.markdown("**This Week's Activity:**")
    st.markdown("""
- Evaluated 12 prospects from regional showcase events
- Flagged 3 five-star targets for priority outreach
- Cross-referenced film review with academic eligibility data
""")

    col1, col2, col3 = st.columns(3)
    col1.metric("Prospects Reviewed", "12")
    col2.metric("Priority Targets", "3")
    col3.metric("Offers Pending", "2")

    st.markdown("**Next Steps:** Schedule official visits for priority targets; submit evaluation reports by Friday.")
