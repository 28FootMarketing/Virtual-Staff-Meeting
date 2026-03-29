import streamlit as st


def status_report():
    st.subheader("Magic – Relationship & Outreach Manager")
    st.markdown("**Role:** Building and maintaining relationships with prospects, families, and high school coaches.")

    st.markdown("**This Week's Activity:**")
    st.markdown("""
- Made contact with 15 prospect families via phone/text
- Attended 2 AAU events and met with 6 coaches
- Sent personalized program info packets to 9 prospects
""")

    col1, col2, col3 = st.columns(3)
    col1.metric("Families Contacted", "15")
    col2.metric("Coaches Met", "6")
    col3.metric("Info Packets Sent", "9")

    st.markdown("**Next Steps:** Arrange campus visit logistics for top 5 prospects; follow up with coaches from weekend events.")
