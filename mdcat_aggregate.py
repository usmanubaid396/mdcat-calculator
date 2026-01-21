import streamlit as st

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(page_title="MDCAT Calculator", page_icon="🩺", layout="centered")

# Custom CSS
st.markdown("""
    <style>
    .big-font { font-size:20px !important; font-weight: bold; }
    .stButton>button { width: 100%; background-color: #0099ff; color: white; border-radius: 10px; }
    .stSuccess { background-color: #d4edda; color: #155724; }
    </style>
    """, unsafe_allow_html=True)

# --- 2. SIDEBAR (YOUR PROFILE) ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3774/3774299.png", width=100) # Doctor Icon
    st.title("👨‍⚕️ Developer Info")
    
    st.markdown("""
    **Name:** Dr. Muhammad Usman  
    
    **College:** Services Institute of Medical Sciences (SIMS), Lahore  
    
    **Contact / WhatsApp:** [+92 304 1381382](https://wa.me/923041381382)
    """)
    
    st.divider()
    
    st.header("⚙️ Settings")
    st.write("Adjust Weightage:")
    w_matric = st.slider("Matric %", 0, 100, 10) / 100
    w_fsc = st.slider("FSc %", 0, 100, 40) / 100
    w_mdcat = st.slider("MDCAT %", 0, 100, 50) / 100

# --- 3. MAIN PAGE ---
st.title("🩺 Universal MDCAT Calculator")
st.write("Calculate your aggregate for **PMDC / NUMS / HEC** instantly.")

# --- Matric Section ---
st.markdown("### 1. Matriculation (SSC)")
col1, col2 = st.columns(2)
with col1:
    matric_obt = st.number_input("Matric Obtained", min_value=0.0, value=1000.0, step=1.0)
with col2:
    matric_tot = st.number_input("Matric Total", min_value=1.0, value=1100.0, step=1.0)

# --- FSc Section ---
st.markdown("### 2. Intermediate (FSc)")
col3, col4 = st.columns(2)
with col3:
    fsc_obt = st.number_input("FSc Obtained", min_value=0.0, value=950.0, step=1.0)
with col4:
    fsc_tot = st.number_input("FSc Total", min_value=1.0, value=1100.0, step=1.0)

# --- MDCAT Section ---
st.markdown("### 3. Entry Test (MDCAT)")
col5, col6 = st.columns(2)
with col5:
    mdcat_obt = st.number_input("MDCAT Obtained", min_value=0.0, value=180.0, step=1.0)
with col6:
    mdcat_tot = st.number_input("MDCAT Total", min_value=1.0, value=200.0, step=1.0)

# --- 4. CALCULATION ---
if st.button("CALCULATE AGGREGATE 🚀"):
    if matric_tot > 0 and fsc_tot > 0 and mdcat_tot > 0:
        p_matric = (matric_obt / matric_tot) * 100
        p_fsc = (fsc_obt / fsc_tot) * 100
        p_mdcat = (mdcat_obt / mdcat_tot) * 100
        
        final_aggregate = (p_matric * w_matric) + (p_fsc * w_fsc) + (p_mdcat * w_mdcat)
        
        st.success(f"🏆 Your Aggregate: {final_aggregate:.4f}%")
        
        st.write("---")
        st.subheader("📊 Detailed Breakdown")
        
        chart_data = {
            "Matric": p_matric * w_matric,
            "FSc": p_fsc * w_fsc,
            "MDCAT": p_mdcat * w_mdcat
        }
        st.bar_chart(chart_data)
        
        st.info(f"""
        - **Matric Contributed:** {p_matric * w_matric:.4f}%
        - **FSc Contributed:** {p_fsc * w_fsc:.4f}%
        - **MDCAT Contributed:** {p_mdcat * w_mdcat:.4f}%
        """)
        
        if final_aggregate > 90:
            st.balloons()
    else:
        st.error("Total marks cannot be zero!")
