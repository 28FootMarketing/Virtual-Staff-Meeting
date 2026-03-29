import streamlit as st


def status_report():
    st.subheader("Bill – Compliance & NCAA Rules Officer")
    st.markdown("**Role:** Ensuring all recruiting activities comply with NCAA/NAIA regulations and institutional policies.")

    st.markdown("**This Week's Activity:**")
    st.markdown("""
- Reviewed 7 recruiting communication logs for compliance
- Updated staff on new NCAA contact period rules effective this cycle
- Submitted required recruiting activity reports to the compliance office
""")

    col1, col2, col3 = st.columns(3)
    col1.metric("Logs Reviewed", "7")
    col2.metric("Rule Updates Issued", "1")
    col3.metric("Reports Filed", "3")

    st.markdown("**Next Steps:** Conduct compliance training refresher for new staff; audit contact logs ahead of the evaluation period.")
