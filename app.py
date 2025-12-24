import streamlit as st

# --- PAGE CONFIG ---
st.set_page_config(page_title="PMC Grant Navigator", page_icon="🇸🇬", layout="wide")

# --- CUSTOM STYLING ---
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #003366; color: white; }
    .report-box { padding: 20px; border-radius: 10px; background-color: white; border-left: 5px solid #003366; box-shadow: 2px 2px 5px rgba(0,0,0,0.1); }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR: CLIENT INPUTS ---
st.sidebar.header("📋 Client Particulars")
industry = st.sidebar.selectbox("Industry", ["Marine & Offshore Engineering", "Manufacturing", "Retail", "Food Services", "Other"])
shareholding = st.sidebar.number_input("Local Shareholding (%)", min_value=0, max_value=100, value=100)
revenue = st.sidebar.number_input("Annual Revenue (SGD Million)", min_value=0.0, value=10.0)
staff_count = st.sidebar.number_input("Staff Count", min_value=1, value=55)
project_desc = st.sidebar.text_area("Project Description", placeholder="e.g., AI adoption for predictive maintenance")

# --- MAIN INTERFACE ---
st.title("🇸🇬 PMC Grant Navigator")
st.subheader("Elite-Tier Advisory for Singapore SMEs")
st.info("Expert-level analysis based on Singapore Budget 2025.")

if st.sidebar.button("Generate Advisory Report"):
    if not project_desc:
        st.error("Please provide a project description to generate the report.")
    else:
        # LOGIC: SME Verification
        is_sme = revenue <= 100 or staff_count <= 200

        # --- REPORT SECTION ---
        st.markdown("### I. EXECUTIVE SUMMARY")
        eligibility = "High" if shareholding >= 30 and is_sme else "Review Required"
        st.success(f"**Eligibility Status:** {eligibility}")
        st.write(f"The company qualifies as an SME. With {shareholding}% local shareholding, they are eligible for core ESG grants.")

        st.markdown("---")
        
        st.markdown("### II. RECOMMENDED GRANT ROADMAP")
        
        # Grant 1: Enterprise Compute Initiative (ECI)
        if "AI" in project_desc.upper():
            with st.expander("🚀 Enterprise Compute Initiative (ECI) - IMDA", expanded=True):
                st.write("**Support:** Up to S$585,000 in cloud credits and consultancy.")
                st.write("**Strategic Fit:** Ideal for the proposed AI adoption project to access high-end computing power.")

        # Grant 2: EDG
        with st.expander("🛠️ Enterprise Development Grant (EDG) - ESG"):
            st.write("**Support:** Up to 50% co-funding for core capabilities.")
            st.write("**Note:** Projects must be led by certified consultants (PMC/SCMC).")

        # Grant 3: WDG (New Budget 2025)
        with st.expander("👥 SkillsFuture Workforce Development Grant (WDG)"):
            st.write("**Support:** Up to 70% funding for job redesign.")
            st.write("**Strategic Fit:** Consolidates multiple schemes for workforce transformation.")

        st.markdown("---")

        st.markdown("### III. PMC ACTION PLAN")
        st.markdown(f"""
        1. **Assessment:** Conduct a digital readiness check via the [IMDA CTOaaS platform](https://services2.imda.gov.sg/ctoaas/).
        2. **Compliance:** Ensure the project does **not** start before grant approval (Non-Retrospective Rule).
        3. **Documentation:** Prepare 3 years of audited financial statements.
        """)
        
        st.warning("**Disclaimer:** This analysis is based on current Budget 2025 data. Final decisions rest with government agencies.")

else:
    st.write("👈 Please enter client details in the sidebar and click 'Generate Advisory Report'.")

# --- FOOTER ---
st.markdown("---")
st.caption("Powered by PMC Grant Navigator | Budget 2025 Edition")
