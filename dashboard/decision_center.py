import streamlit as st
import pandas as pd
from engines.recommendation_engine import build_recommendations

def render_decision_center():
    st.header("Next-best-action & recommendation tracking")
    st.write("Recommendations connect observed signals to testable business and environmental actions.")
    recs = build_recommendations()
    if "action_log" not in st.session_state:
        st.session_state.action_log = pd.DataFrame(columns=["recommendation_id","status","owner","due_date","notes"])
    for r in recs:
        with st.container(border=True):
            st.subheader(f"{r['priority']} · {r['title']}")
            st.markdown(f"**1. What happened?** {r['what_happened']}")
            st.markdown(f"**2. Likely explanation to investigate:** {r['explanation']}")
            st.markdown(f"**3. Recommended action:** {r['action']}")
            st.markdown(f"**4. Estimated financial impact:** {r['financial']}")
            st.markdown(f"**5. Environmental impact:** {r['environmental']}")
            st.markdown(f"**6. How to measure success:** {r['measure']}")
            with st.expander("Track this recommendation"):
                with st.form(f"track_{r['id']}"):
                    status = st.selectbox("Status", ["Accepted","Implemented","Rejected","Under review"], key=f"status_{r['id']}")
                    owner = st.text_input("Owner", key=f"owner_{r['id']}")
                    due = st.date_input("Review / due date", key=f"due_{r['id']}")
                    notes = st.text_area("Decision notes", key=f"notes_{r['id']}")
                    submitted = st.form_submit_button("Save tracking update")
                    if submitted:
                        new = pd.DataFrame([{"recommendation_id":r["id"],"status":status,"owner":owner,
                                             "due_date":str(due),"notes":notes}])
                        st.session_state.action_log = pd.concat([st.session_state.action_log,new],ignore_index=True)
                        st.success("Tracking update saved for this session.")
    st.subheader("Action register")
    if st.session_state.action_log.empty:
        st.caption("No actions tracked yet. Save a recommendation update above.")
    else:
        st.dataframe(st.session_state.action_log, use_container_width=True)
        st.download_button("Download action register (CSV)", st.session_state.action_log.to_csv(index=False),
                           "aquaculture_action_register.csv", "text/csv")
        if st.button("Clear session action register"):
            st.session_state.action_log = pd.DataFrame(columns=["recommendation_id","status","owner","due_date","notes"])
            st.rerun()
