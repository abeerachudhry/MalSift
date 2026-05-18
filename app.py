import streamlit as st
import os
import joblib
from datetime import datetime

from analyzer.hash_analyzer import calculate_hashes
from analyzer.pe_analyzer import analyze_pe
from analyzer.string_extractor import extract_strings
from analyzer.ioc_extractor import extract_iocs
from analyzer.entropy_checker import calculate_entropy
from analyzer.yara_scanner import scan_file
from analyzer.ember_feature_extractor import extract_ember_features

# ==========================================
# PAGE CONFIGURATION & CYBERPUNK DARK THEME
# ==========================================
st.set_page_config(
    page_title="MalSift SOC Dashboard",
    layout="wide",
    page_icon="🛡️"
)

# Custom CSS for Cyber/Dark Hacker Aesthetic & High Visibility Alignment
cyber_theme = """
<style>
    /* Main background and text */
    .stApp {
        background-color: #0d0f12;
        color: #e0e6ed;
        font-family: 'Courier New', Courier, monospace;
    }
    
    /* Headers styling */
    h1, h2, h3 {
        color: #00ff66 !important; /* Cyber Neon Green */
        text-shadow: 0 0 10px rgba(0, 255, 102, 0.3);
        letter-spacing: 1px;
    }

    /* Fix File Uploader visibility (Labels and drop texts) */
    div[data-testid="stFileUploader"] label p {
        color: #ffffff !important;
        font-weight: bold !important;
    }
    div[data-testid="stFileUploaderDropzone"] div div p {
        color: #ffffff !important; /* Forces "Drop suspicious PE/EXE target file here..." to White */
        font-size: 16px !important;
    }
    
    /* UNCOMPROMISING METRIC LABELS: Forces White & Larger Text */
    div[data-testid="stMetric"] label p, 
    div[data-testid="stMetricLabel"] p,
    div[data-testid="stMetric"] [data-testid="stMetricLabel"] {
        color: #ffffff !important;
        font-size: 18px !important; /* Slightly bigger text */
        font-weight: bold !important;
        -webkit-text-fill-color: #ffffff !important;
    }
    div[data-testid="stMetricValue"] {
        font-size: 26px !important;
        color: #00ff66 !important;
        font-weight: bold;
    }
    
    /* Tab Titles Visibility & Interaction */
    button[data-baseweb="tab"] p {
        color: #ffffff !important; /* Unselected tabs are now bright white */
        font-size: 15px !important;
        font-weight: bold !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] p {
        color: #ff3333 !important; /* Selected tab stays/turns Red as requested */
        text-shadow: 0 0 8px rgba(255, 51, 51, 0.5);
    }
    button[data-baseweb="tab"]:hover p {
        color: #ff3333 !important; /* Hover effect turns Red */
    }
    
    /* Download Button High Contrast Styling */
    div.stDownloadButton > button {
        background-color: #161b22 !important;
        color: #00ff66 !important; /* Neon green text on dark block */
        border: 2px solid #00ff66 !important;
        font-weight: bold !important;
        font-size: 16px !important;
        transition: all 0.3s ease;
    }
    div.stDownloadButton > button:hover {
        background-color: #00ff66 !important;
        color: #0d0f12 !important; /* Inverts on hover: dark text on neon green background */
        box-shadow: 0 0 15px #00ff66;
    }

    /* Styled code/data output blocks */
    code, pre {
        background-color: #161b22 !important;
        color: #33ff33 !important;
        border: 1px solid #00ff6633;
    }
    
    /* Accent lines */
    hr {
        border-color: #00ff6633 !important;
    }
</style>
"""
st.markdown(cyber_theme, unsafe_allow_html=True)

# Load the AI model
@st.cache_resource
def load_model():
    return joblib.load("models/ember_model.pkl")

model = load_model()

# ==========================================
# HEADER SECTION
# ==========================================
st.markdown("<h1 style='text-align: center; margin-bottom: 0;'>☣️ M A L S I F T ☣️</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #aaa; font-size: 14px;'>Static Malware Analysis & ML Detection Framework</p>", unsafe_allow_html=True)
st.markdown("---")

# ==========================================
# FILE UPLOAD PANEL
# ==========================================
st.subheader("📥 Target Acquisition")
uploaded_file = st.file_uploader("Drop suspicious PE/EXE target file here...", type=["exe"])

# Report Storage Initializer
report_data = ""

if uploaded_file is not None:
    # Save target file safely
    os.makedirs("uploads", exist_ok=True)
    save_path = os.path.join("uploads", uploaded_file.name)
    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Build initial text report structure
    report_data += f"==== MALSIFT MALWARE ANALYSIS REPORT ====\n"
    report_data += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    report_data += f"Target File: {uploaded_file.name}\n"
    report_data += f"Size: {uploaded_file.size} bytes\n\n"

    # ==========================================
    # WORKSPACE LAYOUT: SIDE-BY-SIDE METRICS
    # ==========================================
    st.markdown("### 🖥️ Dashboard Overview")
    
    # Fetching data early for Summary Cards
    hashes = calculate_hashes(save_path)
    entropy = calculate_entropy(save_path)
    features = extract_ember_features(save_path)
    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0]
    malware_prob = float(probability[1])

    # Render Metrics Row
    m_col1, m_col2, m_col3 = st.columns(3)
    
    with m_col1:
        st.metric(label="📊 File Entropy", value=f"{entropy:.4f}")
        if entropy > 7.0:
            st.error("Highly Encrypted / Packed")
        elif entropy > 6.0:
            st.warning("Suspicious Variance")
        else:
            st.success("Normal Entropy Signature")

    with m_col2:
        risk_label = "CRITICAL" if malware_prob >= 0.7 else ("SUSPICIOUS" if malware_prob >= 0.4 else "CLEAN")
        st.metric(label="🤖 ML Risk Engine Status", value=risk_label)
        if risk_label == "CRITICAL":
            st.error(f"Malware Confidence: {malware_prob*100:.1f}%")
        elif risk_label == "SUSPICIOUS":
            st.warning(f"Malware Confidence: {malware_prob*100:.1f}%")
        else:
            st.success(f"Benign Confidence: {probability[0]*100:.1f}%")

    with m_col3:
        yara_results = scan_file(save_path)
        st.metric(label="🛡️ YARA Signatures Matched", value=len(yara_results) if yara_results else "0")
        if yara_results:
            st.error("Known Bad Signatures Alert!")
        else:
            st.success("No Known Signatures Tripped")

    st.markdown("---")

    # ==========================================
    # DEEP ANALYSIS WORKSPACE (TABBED LAYOUT)
    # ==========================================
    st.markdown("### 🔍 Deep Inspection Workspace")
    
    tab1, tab2, tab3, tab4 = st.tabs([
        "📄 Meta & Hashes", 
        "⚙️ PE Headers & Strings", 
        "🌐 IOC Extraction", 
        "🔮 Threat Intelligence Report"
    ])

    # --- TAB 1: FILE METADATA & HASHES ---
    with tab1:
        col_t1_1, col_t1_2 = st.columns(2)
        with col_t1_1:
            st.markdown("#### File Parameters")
            st.json({
                "Filename": uploaded_file.name,
                "Size (Bytes)": uploaded_file.size,
                "Internal Path": save_path
            })
        with col_t1_2:
            st.markdown("#### Cryptographic Fingerprints")
            st.code(f"MD5:    {hashes['MD5']}\nSHA256: {hashes['SHA256']}", language="bash")
        
        report_data += f"MD5: {hashes['MD5']}\nSHA256: {hashes['SHA256']}\n\n"

    # --- TAB 2: PE DETAILS & STRINGS (NOW COMPLETELY PARALLEL) ---
    with tab2:
        pe_info = analyze_pe(save_path)
        strings = extract_strings(save_path)

      
        col_t2_1, col_t2_2, col_t2_3 = st.columns([1, 1.5, 1.5])
        
        with col_t2_1:
            st.markdown("#### Execution Architecture")
            st.code(f"Entry Point: {pe_info['EntryPoint']}\nImage Base:  {pe_info['ImageBase']}", language="yaml")
        
        with col_t2_2:
            st.markdown("#### Imported Security APIs (First 30)")
            st.dataframe(pe_info["ImportedAPIs"], use_container_width=True, height=300)
            
        with col_t2_3:
            st.markdown("#### Extracted Strings (Sample)")
            formatted_strings = "\n".join(strings[:20]) if isinstance(strings, list) else str(strings[:300])
            st.code(formatted_strings, language="text")

        report_data += f"Entry Point: {pe_info['EntryPoint']}\nImage Base: {pe_info['ImageBase']}\n\n"

    # --- TAB 3: INDICATORS OF COMPROMISE (IOCs) ---
    with tab3:
        iocs = extract_iocs(strings)
        st.markdown("#### Network Threat Indicators")
        
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown("**Target IPs:**")
            st.write(iocs["IPs"] if iocs["IPs"] else "None Found")
        with c2:
            st.markdown("**Target Domains:**")
            st.write(iocs["Domains"] if iocs["Domains"] else "None Found")
        with c3:
            st.markdown("**Target URLs:**")
            st.write(iocs["URLs"] if iocs["URLs"] else "None Found")

        report_data += f"IOCs Extracted:\nIPs: {iocs['IPs']}\nURLs: {iocs['URLs']}\nDomains: {iocs['Domains']}\n\n"

    # --- TAB 4: FINAL INTELLIGENCE REPORT ---
    with tab4:
        st.markdown("#### AI Vector Classification Analysis")
        
        risk_color = "red" if risk_label == "CRITICAL" else ("orange" if risk_label == "SUSPICIOUS" else "green")
        st.markdown(f"Verdict: <b style='color:{risk_color}; font-size: 20px;'>{risk_label}</b>", unsafe_allow_html=True)
        
        st.write("Confidence Matrix Metrics:")
        st.progress(malware_prob)
        st.json({
            "Classification Verdict": "MALICIOUS" if prediction == 1 else "BENIGN",
            "Malicious Probability Score": malware_prob,
            "Benign Probability Score": float(probability[0])
        })

        if yara_results:
            st.markdown("#### Triggered YARA Rules Vector")
            st.code(str(yara_results))

        report_data += f"--- CRITICAL ANALYSIS SUMMARY ---\n"
        report_data += f"AI Classification: {'MALICIOUS' if prediction == 1 else 'BENIGN'}\n"
        report_data += f"Malware Vector Score: {malware_prob}\n"
        report_data += f"YARA Signatures Logged: {yara_results if yara_results else 'None'}\n"
        report_data += f"Entropy Score Matrix: {entropy}\n"

        st.markdown("---")
        st.markdown("#### Export Tactical Artifacts")
        
        st.download_button(
            label="⚡ DOWNLOAD CRYPTOGRAPHIC REPORT",
            data=report_data,
            file_name=f"MalSift_Intel_Report_{uploaded_file.name}.txt",
            mime="text/plain",
            use_container_width=True
        )