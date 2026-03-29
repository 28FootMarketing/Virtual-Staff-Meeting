import streamlit as st


def status_report():
    st.subheader("Maya – Academic & Eligibility Advisor")
    st.markdown("**Role:** Monitoring academic standing and NCAA/NAIA eligibility for all prospects.")

    st.markdown("**This Week's Activity:**")
    st.markdown("""
- Reviewed transcripts for 10 incoming prospects
- Confirmed eligibility clearance for 6 prospects
- Flagged 2 prospects requiring additional coursework review
""")

    col1, col2, col3 = st.columns(3)
    col1.metric("Transcripts Reviewed", "10")
    col2.metric("Cleared", "6")
    col3.metric("Pending Review", "2")

    st.markdown("**Next Steps:** Follow up with academic advisors at prospect high schools; submit eligibility documentation to compliance office.")
