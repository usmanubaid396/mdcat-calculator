import streamlit as st
import plotly.express as px
import pandas as pd

# --- 1. SEO OPTIMIZED CONFIGURATION (Crucial for Google Ranking) ---
st.set_page_config(
    page_title="MDCAT Aggregate Calculator 2025 | UHS, NUMS & PMDC Formula",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://wa.me/923041381382',
        'About': "The #1 MDCAT Aggregate Calculator by Dr. Muhammad Usman."
    }
)

# --- 2. ELITE CSS STYLING ---
st.markdown("""
    <style>
    .stApp { background-color: #f8fafc; }
    .css-card {
        background-color: white; padding: 2rem; border-radius: 15px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.05); border: 1px solid #e2e8f0; text-align: center;
    }
    div.stButton > button {
        background: linear-gradient(90deg, #1e293b 0%, #0f172a 100%);
        color: #fbbf24; font-weight: bold; padding: 15px 30px; border-radius: 10px; width: 100%;
        text-transform: uppercase; letter-spacing: 1px; border: 1px solid #fbbf24;
    }
    div.stButton > button:hover { background: #fbbf24; color: #0f172a; border: 1px solid #0f172a; }
    h1, h2, h3 { color: #0f172a; font-family: 'Helvetica Neue', sans-serif; }
    </style>
    """, unsafe_allow_html=True)

# --- 3. SIDEBAR ---
with st.sidebar:
    try:
        st.image("profile.jpg", width=140)
    except:
        st.image("https://cdn-icons-png.flaticon.com/512/8815/8815112.png", width=120)

    st.markdown("""
    <div style='text-align: center; color: #1e293b;'>
        <h2 style='margin-bottom:0;'>Dr. Muhammad Usman</h2>
        <p style='color: #64748b; font-size: 14px;'>Services Institute of Medical Sciences (SIMS)</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.divider()
    st.markdown("""
    <a href="https://wa.me/923041381382" target="_blank">
        <button style="width: 100%; background-color: #25D366; color: white; border: none; padding: 10px; border-radius: 8px; font-weight: bold; cursor: pointer;">
            💬 WhatsApp for Mentorship
        </button>
    </a>
    """, unsafe_allow_html=True)
    
    st.divider()
    st.caption("⚙️ **Formula Settings**")
    w_matric = st.slider("Matric Weightage", 0.0, 1.0, 0.10)
    w_fsc = st.slider("FSc Weightage", 0.0, 1.0, 0.40)
    w_mdcat = st.slider("MDCAT Weightage", 0.0, 1.0, 0.50)

# --- 4. MAIN CALCULATOR UI ---
col_logo, col_title = st.columns([1, 5])
with col_logo:
    st.image("https://cdn-icons-png.flaticon.com/512/2966/2966334.png", width=80)
with col_title:
    st.title("MDCAT Aggregate Calculator 2025")
    st.markdown("**Official Formula** • **100% Accurate** • **UHS / NUMS / SZABMU**")

st.divider()

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("##### 📘 Matriculation")
    matric_obt = st.number_input("Obtained Marks", value=1020.0, step=1.0, key="m_obt")
    matric_tot = st.number_input("Total Marks", value=1100.0, step=1.0, key="m_tot")
with c2:
    st.markdown("##### 📗 Intermediate (FSc)")
    fsc_obt = st.number_input("Obtained Marks", value=980.0, step=1.0, key="f_obt")
    fsc_tot = st.number_input("Total Marks", value=1100.0, step=1.0, key="f_tot")
with c3:
    st.markdown("##### 📕 MDCAT / Entry Test")
    mdcat_obt = st.number_input("Obtained Marks", value=185.0, step=1.0, key="e_obt")
    mdcat_tot = st.number_input("Total Marks", value=200.0, step=1.0, key="e_tot")

st.write("")

if st.button("✨ CALCULATE AGGREGATE NOW"):
    if matric_tot > 0 and fsc_tot > 0 and mdcat_tot > 0:
        perc_matric = (matric_obt / matric_tot) * 100
        perc_fsc = (fsc_obt / fsc_tot) * 100
        perc_mdcat = (mdcat_obt / mdcat_tot) * 100
        final_agg = (perc_matric * w_matric) + (perc_fsc * w_fsc) + (perc_mdcat * w_mdcat)
        
        st.write("")
        st.markdown(f"""
        <div class="css-card">
            <h4 style='color: #64748b; margin:0; letter-spacing: 2px;'>YOUR FINAL AGGREGATE</h4>
            <h1 style='font-size: 60px; color: #0f172a; margin: 10px 0;'>{final_agg:.4f}%</h1>
            <hr style='border: 0; border-top: 1px solid #e2e8f0; margin: 20px 0;'>
            <p style='color: #c29d59; font-weight: bold; font-size: 18px;'>
                {'🌟 Excellent - Likely Public Sector' if final_agg > 91.5 else '✅ Good - Likely BDS / Private' if final_agg > 88 else '⚠️ Competitive Zone'}
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Charts
        st.write("")
        chart_col1, chart_col2 = st.columns([2, 1])
        with chart_col1:
            df = pd.DataFrame({
                "Category": ["Matric", "FSc", "MDCAT"],
                "Your Points": [perc_matric*w_matric, perc_fsc*w_fsc, perc_mdcat*w_mdcat],
                "Max Points": [w_matric*100, w_fsc*100, w_mdcat*100]
            })
            fig_bar = px.bar(df, x="Category", y=["Your Points", "Max Points"], barmode="group",
                             color_discrete_sequence=["#c29d59", "#0f172a"])
            fig_bar.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig_bar, use_container_width=True)
        with chart_col2:
            fig_pie = px.pie(df, values='Your Points', names='Category', hole=0.6,
                             color_discrete_sequence=["#94a3b8", "#0f172a", "#c29d59"])
            fig_pie.update_layout(showlegend=False, paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig_pie, use_container_width=True)

# --- 5. THE "SEO NUCLEAR" BLOG SECTION ---
st.write("")
st.divider()

col_blog, col_merit = st.columns([2, 1])

with col_blog:
    st.markdown("""
    ## 🏆 The Ultimate MDCAT Aggregate Calculator 2025
    
    Welcome to Pakistan's most trusted **MDCAT Aggregate Calculator**. This tool is designed for future doctors applying to **MBBS and BDS** programs across Punjab (UHS), Sindh (JSMU), KPK (KMU), and Federal (SZABMU) regions.
    
    ### 🔢 How is the Aggregate Calculated? (PMDC Formula)
    According to the latest **Pakistan Medical & Dental Council (PMDC)** regulations for the 2024-25 session, the merit calculation formula is:
    
    1.  **Matriculation / SSC:** 10% Weightage
    2.  **Intermediate / FSc (Pre-Medical):** 40% Weightage
    3.  **MDCAT (Entry Test):** 50% Weightage
    
    *Formula:* `Aggregate = (Matric% x 0.10) + (FSc% x 0.40) + (MDCAT% x 0.50)`
    
    ### 🏛️ University Specific Formulas
    * **UHS Lahore:** Follows the standard 10-40-50 formula.
    * **NUMS (National University of Medical Sciences):** Often uses 50% MDCAT, 40% FSc, and 10% Matric, but this can vary. Use the **Settings Slider** in the sidebar to adjust for NUMS.
    * **SZABMU (Islamabad):** Follows the PMDC standard.
    
    ### ❓ Frequently Asked Questions (FAQs)
    
    **Q: What is a safe aggregate for King Edward (KEMU)?** A: For Open Merit, KEMU usually closes above **93.5%**. For Reciprocal seats, it may drop slightly.
    
    **Q: How do I calculate aggregate if I am an A-Level student?** A: You must use your **Equivalence Certificate** marks issued by IBCC in the "Matric" and "FSc" fields above.
    
    **Q: Is this calculator accurate for Private Medical Colleges?** A: Yes! Most private colleges (CMH, FMH, Shalamar) use the same PMDC formula.
    """)

with col_merit:
    st.markdown("### 📉 Last Year's Closing Merit (Punjab)")
    st.info("These are estimated closing aggregates for Open Merit MBBS (2023-24):")
    
    merit_data = pd.DataFrame({
        "College": ["KEMU Lahore", "AIMC Lahore", "SIMS Lahore", "FJMU Lahore", "Nishtar Multan", "RMC Rawalpindi"],
        "Closing %": ["93.55%", "92.64%", "91.80%", "91.20%", "91.05%", "90.85%"]
    })
    st.dataframe(merit_data, hide_index=True)
    
    st.markdown("### 📞 Get Admission Guidance")
    st.write("Confused about your aggregate? Need help with preference lists?")
    st.markdown("**Dr. Muhammad Usman (SIMS)** is available for mentorship.")
    st.link_button("Contact on WhatsApp", "https://wa.me/923041381382")

st.markdown("---")
st.markdown("<center>Developed with ❤️ by Dr. Usman | © 2025 MDCAT Prep Tools</center>", unsafe_allow_html=True)
