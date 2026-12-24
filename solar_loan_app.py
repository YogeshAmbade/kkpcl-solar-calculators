import streamlit as st
import os
from datetime import datetime

st.set_page_config(page_title="PM सूर्य घर योजना - KKPCL सोलर कैलकुलेटर", page_icon="☀️", layout="centered")

page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #fff8eb 0%, #ffe4b5 45%, #e3f2fd 100%);
}
.block-container {
    background-color: rgba(255, 255, 255, 0.96);
    padding: 2rem !important;
    border-radius: 18px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.12);
    border-top: 8px solid #ff8c00;
}
.solar-banner {
    background: linear-gradient(90deg, #ff7b00 0%, #ffb700 100%);
    color: white;
    padding: 15px;
    border-radius: 12px;
    text-align: center;
    margin-bottom: 20px;
}
.solar-banner h1 { color: white !important; font-size: 1.5rem !important; margin: 0 !important; }
.solar-banner p { color: #fffdf5 !important; font-size: 0.95rem !important; margin: 5px 0 0 0 !important; }
div.stButton > button:first-child {
    background: linear-gradient(90deg, #1b5e20 0%, #2e7d32 100%);
    color: white;
    font-weight: bold;
    border-radius: 10px;
    width: 100%;
    padding: 0.6rem;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

logo_col, title_col = st.columns([1, 4])
with logo_col:
    if os.path.exists("logo.png"):
        st.image("logo.png", width=105)
    elif os.path.exists("Logo.png"):
        st.image("Logo.png", width=105)

with title_col:
    st.markdown("""
    <div style="padding-top: 4px;">
        <h3 style="margin: 0; color: #1b5e20; font-weight: 800;">KUTUMBAKAM KRISHAK PRODUCER COMPANY LTD.</h3>
        <p style="margin: 2px 0 0 0; color: #444; font-size: 0.92rem;"><b>PM-Surya Ghar Subsidy & Bank Loan Guidance Desk</b></p>
        <p style="margin: 4px 0 0 0; color: #d84315; font-size: 0.95rem; font-weight: bold;">📞 संपर्क सूत्र: Yogesh Ambade (+91-7828856009) | मोहला, छत्तीसगढ़</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="solar-banner">
    <h1>☀️ PM सूर्य घर : मुफ्त बिजली योजना (छत्तीसगढ़)</h1>
    <p>रूफटॉप सोलर सब्सिडी, बैंक लोन EMI एवं CIBIL पात्रता कैलकुलेटर</p>
</div>
""", unsafe_allow_html=True)

# ग्राहक विवरण
cust_col1, cust_col2 = st.columns(2)
with cust_col1:
    customer_name = st.text_input("👤 ग्राहक का नाम (Quotation के लिए):", placeholder="उदा. रमेश कुमार साहू")
with cust_col2:
    customer_mobile = st.text_input("📱 ग्राहक का मोबाइल नंबर:", placeholder="उदा. 98261XXXXX")

# सोलर व लोन इनपुट
col_in1, col_in2 = st.columns(2)
with col_in1:
    system_kw = st.selectbox("⚡ सोलर सिस्टम क्षमता चुनें (kW में):", [1, 2, 3, 5, 10])
with col_in2:
    total_cost = st.number_input("💰 प्रोजेक्ट की कुल लागत (₹ में):", min_value=50000, value=190000, step=5000)

interest_rate = st.slider("🏦 बैंक ब्याज दर (% प्रति वर्ष):", min_value=6.0, max_value=15.0, value=7.0, step=0.25)
tenure_years = st.slider("📅 लोन की अवधि (साल में):", min_value=1, max_value=10, value=5)

# CIBIL स्कोर एवं पात्रता सेक्शन
st.markdown("### 🔍 CIBIL स्कोर और लोन पात्रता जाँच (Pre-Sanction Check)")
cibil_col1, cibil_col2 = st.columns([2, 1])
with cibil_col1:
    cibil_range = st.selectbox(
        "📊 ग्राहक का CIBIL स्कोर चुनें:",
        [
            "750 या उससे अधिक (उत्कृष्ट - Excellent)",
            "700 से 749 (अच्छा - Good)",
            "650 से 699 (सामान्य - Average)",
            "650 से कम या पुराना बकाया (Low / Overdue)",
            "नया आवेदक / कोई पुराना लोन नहीं (New to Credit -1)"
        ]
    )
with cibil_col2:
    st.markdown("<br>", unsafe_allow_html=True)
    st.link_button("🌐 फ्री CIBIL स्कोर देखें", "https://cibil.com")

# सब्सिडी व EMI गणना
if system_kw == 1:
    central_subsidy, state_subsidy = 30000, 15000
elif system_kw == 2:
    central_subsidy, state_subsidy = 60000, 30000
else:
    central_subsidy, state_subsidy = 78000, 30000

total_subsidy = central_subsidy + state_subsidy
loan_amount = max(0, total_cost - total_subsidy)

monthly_rate = interest_rate / (12 * 100)
months = tenure_years * 12
emi = (loan_amount * monthly_rate * ((1 + monthly_rate) ** months)) / (((1 + monthly_rate) ** months) - 1) if loan_amount > 0 else 0

if st.button("☀️ EMI, सरकारी सब्सिडी और लोन पात्रता कैलकुलेट करें"):
    st.subheader("📊 सरकारी सब्सिडी विवरण (Subsidy Breakdown)")
    col1, col2, col3 = st.columns(3)
    col1.metric("केंद्र सरकार सब्सिडी", f"₹ {central_subsidy:,.0f}")
    col2.metric("छत्तीसगढ़ राज्य सब्सिडी", f"₹ {state_subsidy:,.0f}")
    col3.metric("कुल सब्सिडी (Total)", f"₹ {total_subsidy:,.0f}")
    
    st.divider()
    st.info(f"🏦 **शुद्ध बैंक लोन राशि (सब्सिडी घटाने के बाद):** ₹ {loan_amount:,.0f}")
    st.success(f"💳 **अनुमानित मासिक EMI ({tenure_years} वर्ष के लिए):** ₹ {emi:,.2f} प्रति माह")

    # CIBIL पात्रता सलाह
    st.subheader("✅ बैंक लोन पात्रता रिपोर्ट (CIBIL Assessment)")
    if "750" in cibil_range or "700" in cibil_range:
        eligibility_status = "उच्च पात्रता (High Approval Chance) — कम ब्याज दर पर तेज़ लोन स्वीकृति संभव।"
        st.success(f"🟢 **स्थिति:** {eligibility_status}")
    elif "650 से 699" in cibil_range or "New to Credit" in cibil_range:
        eligibility_status = "मध्यम पात्रता (Moderate) — पिछले 6 महीने का बैंक स्टेटमेंट व बिजली बिल नाम मिलान अनिवार्य।"
        st.warning(f"🟡 **स्थिति:** {eligibility_status}")
    else:
        eligibility_status = "कम पात्रता (High Rejection Risk) — समाधान: परिवार के किसी अच्छे CIBIL वाले सदस्य को Co-Applicant बनाएं या बिजली बिल उनके नाम ट्रांसफर करें।"
        st.error(f"🔴 **स्थिति:** {eligibility_status}")

    # कोटेशन स्लिप डाउनलोड
    today_date = datetime.now().strftime("%d-%m-%Y")
    c_name = customer_name if customer_name.strip() else "सम्माननीय ग्राहक"
    c_mob = customer_mobile if customer_mobile.strip() else "उपलब्ध नहीं"

    receipt_text = f"""====================================================
KUTUMBAKAM KRISHAK PRODUCER COMPANY LTD. (KKPCL)
PM-Surya Ghar Subsidy & Bank Loan Guidance Desk
संपर्क: Yogesh Ambade (+91-7828856009) | मोहला, छत्तीसगढ़
====================================================
दिनांक: {today_date}
ग्राहक का नाम: {c_name}
मोबाइल नंबर: {c_mob}
----------------------------------------------------
सोलर सिस्टम क्षमता: {system_kw} kW
प्रोजेक्ट की कुल अनुमानित लागत: ₹ {total_cost:,.0f}

[सरकारी सब्सिडी विवरण]
1. केंद्र सरकार सब्सिडी: ₹ {central_subsidy:,.0f}
2. छत्तीसगढ़ राज्य सब्सिडी: ₹ {state_subsidy:,.0f}
----------------------------------------------------
कुल सरकारी सब्सिडी: ₹ {total_subsidy:,.0f}
----------------------------------------------------

[बैंक लोन एवं EMI विवरण]
शुद्ध बैंक लोन राशि: ₹ {loan_amount:,.0f}
ब्याज दर: {interest_rate}% प्रति वर्ष | अवधि: {tenure_years} वर्ष
अनुमानित मासिक EMI: ₹ {emi:,.2f} प्रति माह

[CIBIL एवं लोन पात्रता जांच]
चयनित CIBIL श्रेणी: {cibil_range}
पात्रता सुझाव: {eligibility_status}
====================================================
*नोट: यह कोटेशन केवल अनुमानित सब्सिडी एवं EMI जानकारी के लिए है।
"""
    st.download_button(
        label="📥 ग्राहक कोटेशन स्लिप डाउनलोड करें (CIBIL रिपोर्ट सहित)",
        data=receipt_text,
        file_name=f"KKPCL_Solar_Quotation_{c_name.replace(' ', '_')}.txt",
        mime="text/plain"
    )

st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #333; font-size: 0.9rem;">
    <b>🏢 Kutumbakam Krishak Producer Company Limited (KKPCL)</b><br>
    📞 संपर्क करें: <b>Yogesh Ambade (+91-7828856009)</b> | मोहला, छत्तीसगढ़<br>
    <span style="font-size: 0.78rem; color: #666;">*नोट: यह कैलकुलेटर केवल अनुमानित सब्सिडी एवं बैंक EMI की जानकारी के लिए है।</span>
</div>
""", unsafe_allow_html=True)
