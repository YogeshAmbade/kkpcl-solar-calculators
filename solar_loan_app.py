import streamlit as st
import pandas as pd
import os
import urllib.parse
from datetime import datetime

st.set_page_config(page_title="PM सूर्य घर योजना - KKPCL सोलर सलाहकार", page_icon="☀️", layout="centered")

# कस्टम थीम और स्टाइल
page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #fff8eb 0%, #ffe4b5 45%, #e3f2fd 100%);
}
.block-container {
    background-color: rgba(255, 255, 255, 0.97);
    padding: 1.8rem !important;
    border-radius: 18px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.12);
    border-top: 8px solid #ff8c00;
}
.solar-banner {
    background: linear-gradient(90deg, #ff7b00 0%, #ffb700 100%);
    color: white;
    padding: 14px;
    border-radius: 12px;
    text-align: center;
    margin-bottom: 18px;
}
.solar-banner h1 { color: white !important; font-size: 1.45rem !important; margin: 0 !important; }
.solar-banner p { color: #fffdf5 !important; font-size: 0.92rem !important; margin: 4px 0 0 0 !important; }
div.stButton > button:first-child {
    background: linear-gradient(90deg, #1b5e20 0%, #2e7d32 100%);
    color: white;
    font-weight: bold;
    border-radius: 10px;
    width: 100%;
    padding: 0.65rem;
    font-size: 1.05rem;
}
.wa-btn {
    display: inline-block;
    width: 100%;
    background-color: #25D366;
    color: white !important;
    text-align: center;
    padding: 10px 16px;
    font-size: 1rem;
    font-weight: bold;
    border-radius: 10px;
    text-decoration: none !important;
    box-shadow: 0 4px 10px rgba(37, 211, 102, 0.3);
    margin-bottom: 10px;
}
.wa-btn:hover {
    background-color: #1ebe57;
    color: white !important;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# कंपनी लोगो और हेडर
logo_col, title_col = st.columns([1, 4])
with logo_col:
    if os.path.exists("logo.png"):
        st.image("logo.png", width=105)
    elif os.path.exists("Logo.png"):
        st.image("Logo.png", width=105)

with title_col:
    st.markdown("""
    <div style="padding-top: 2px;">
        <h3 style="margin: 0; color: #1b5e20; font-weight: 800; font-size: 1.2rem;">KUTUMBAKAM KRISHAK PRODUCER COMPANY LTD.</h3>
        <p style="margin: 2px 0 0 0; color: #444; font-size: 0.9rem;"><b>PM-Surya Ghar Subsidy & Bank Loan Guidance Desk</b></p>
        <p style="margin: 4px 0 0 0; color: #d84315; font-size: 0.92rem; font-weight: bold;">📞 संपर्क सूत्र: Yogesh Ambade (+91-7828856009) | मोहला, छत्तीसगढ़</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="solar-banner">
    <h1>☀️ PM सूर्य घर : मुफ्त बिजली योजना (छत्तीसगढ़)</h1>
    <p>सोलर सब्सिडी, बैंक EMI, बिजली बचत ग्राफ एवं आवश्यक दस्तावेज़ गाइड</p>
</div>
""", unsafe_allow_html=True)

# 3 मुख्य टैब्स (Tabs)
tab1, tab2, tab3 = st.tabs(["🧮 सोलर व EMI कैलकुलेटर", "📋 आवश्यक दस्तावेज़", "🚀 योजना के 6 चरण"])

with tab1:
    # 1. ग्राहक विवरण
    st.subheader("1️⃣ ग्राहक एवं बिजली बिल विवरण")
    c_col1, c_col2 = st.columns(2)
    with c_col1:
        customer_name = st.text_input("👤 ग्राहक का नाम:", placeholder="उदा. रमेश कुमार साहू")
    with c_col2:
        customer_mobile = st.text_input("📱 ग्राहक का WhatsApp नंबर:", placeholder="उदा. 98261XXXXX")

    monthly_bill = st.number_input("🧾 वर्तमान मासिक बिजली बिल (₹ में):", min_value=100, max_value=50000, value=700, step=100)
    
    # छत्तीसगढ़ (CSPDCL) दरों के अनुसार सटीक kW सुझाव
    if monthly_bill <= 400:
        suggested_kw = 1
    elif monthly_bill < 600:
        suggested_kw = 2
    elif monthly_bill <= 1800:
        suggested_kw = 3
    elif monthly_bill <= 3500:
        suggested_kw = 5
    else:
        suggested_kw = 10

    st.caption(f"💡 **छत्तीसगढ़ (CSPDCL) स्मार्ट सुझाव:** ₹{monthly_bill:,.0f} मासिक बिजली बिल और भविष्य की ज़रूरत व पूर्ण सब्सिडी लाभ के लिए **{suggested_kw} kW** का सोलर सिस्टम सबसे उपयुक्त रहेगा।")

    # 2. सिस्टम एवं लोन सेटिंग
    st.subheader("2️⃣ सोलर सिस्टम व बैंक लोन विवरण")
    in_col1, in_col2 = st.columns(2)
    with in_col1:
        kw_options = [1, 2, 3, 5, 10]
        default_idx = kw_options.index(suggested_kw)
        system_kw = st.selectbox("⚡ सोलर सिस्टम क्षमता चुनें (kW में):", kw_options, index=default_idx)
    with in_col2:
        default_costs = {1: 75000, 2: 140000, 3: 195000, 5: 310000, 10: 580000}
        total_cost = st.number_input("💰 प्रोजेक्ट की कुल लागत (₹ में):", min_value=50000, value=default_costs.get(system_kw, 195000), step=5000)

    # छत की जगह और पैनल जानकारी
    roof_area = system_kw * 100
    panel_count = round((system_kw * 1000) / 540)
    st.info(f"🏠 **तकनीकी आवश्यकता:** {system_kw} kW के लिए लगभग **{roof_area} वर्ग फुट (sq. ft.)** छाया-मुक्त छत और लगभग **{panel_count} सोलर पैनल** (540W) लगेंगे।")

    interest_rate = st.slider("🏦 बैंक ब्याज दर (% प्रति वर्ष):", min_value=6.0, max_value=15.0, value=7.0, step=0.25)
    tenure_years = st.slider("📅 लोन की अवधि (साल में):", min_value=1, max_value=10, value=5)

    # 3. CIBIL चेक सेक्शन
    st.subheader("3️⃣ CIBIL स्कोर और लोन पात्रता (Pre-Sanction Check)")
    cb_col1, cb_col2 = st.columns([2, 1])
    with cb_col1:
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
    with cb_col2:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<a href="https://cibil.com" target="_blank" style="display:inline-block; width:100%; background:#1565c0; color:white; text-align:center; padding:8px; border-radius:8px; text-decoration:none; font-weight:bold;">🌐 फ्री CIBIL देखें</a>', unsafe_allow_html=True)

    # गणना (Calculations)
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

    # बिजली बचत और Payback गणना
    monthly_units = system_kw * 120
    estimated_bill_value = max(monthly_bill, monthly_units * 5.5)
    monthly_savings = round(estimated_bill_value)
    annual_savings = monthly_savings * 12
    payback_years = round(loan_amount / annual_savings, 1) if annual_savings > 0 else 0
    savings_25_years = (annual_savings * 25) - loan_amount

    if st.button("☀️ संपूर्ण सब्सिडी, EMI और बचत रिपोर्ट निकालें"):
        st.markdown("---")
        st.subheader("📊 1. सरकारी सब्सिडी विवरण (केंद्र + छत्तीसगढ़ राज्य)")
        s_col1, s_col2, s_col3 = st.columns(3)
        s_col1.metric("केंद्र सरकार सब्सिडी", f"₹ {central_subsidy:,.0f}")
        s_col2.metric("छत्तीसगढ़ राज्य सब्सिडी", f"₹ {state_subsidy:,.0f}")
        s_col3.metric("कुल सरकारी सब्सिडी", f"₹ {total_subsidy:,.0f}")

        st.subheader("🏦 2. बैंक लोन एवं मासिक EMI")
        l_col1, l_col2 = st.columns(2)
        l_col1.info(f"**शुद्ध बैंक लोन राशि:**\n### ₹ {loan_amount:,.0f}")
        l_col2.success(f"**मासिक EMI ({tenure_years} वर्ष):**\n### ₹ {emi:,.2f} / माह")

        st.subheader("💡 3. बिजली उत्पादन, बचत और मुनाफा (ROI Analysis)")
        r_col1, r_col2, r_col3 = st.columns(3)
        r_col1.metric("मासिक बिजली लाभ", f"₹ {monthly_savings:,.0f}/माह")
        r_col2.metric("लागत वसूली (Payback)", f"{payback_years} वर्ष")
        r_col3.metric("25 साल में शुद्ध लाभ", f"₹ {savings_25_years:,.0f}")

        # 25 साल का तुलनात्मक ग्राफ
        years_list = [f"वर्ष {y}" for y in range(1, 26, 5)]
        without_solar = [annual_savings * y for y in range(1, 26, 5)]
        with_solar_cost = [loan_amount for _ in range(1, 26, 5)]
        chart_df = pd.DataFrame({
            "सोलर से कुल बिजली लाभ (₹)": without_solar,
            "सोलर की शुद्ध लागत (₹)": with_solar_cost
        }, index=years_list)
        st.bar_chart(chart_df)

        # CIBIL रिपोर्ट
        st.subheader("🔍 4. CIBIL पात्रता सलाह")
        if "750" in cibil_range or "700" in cibil_range:
            elig_msg = "उच्च पात्रता (High Approval Chance) — कम ब्याज दर पर तेज़ लोन स्वीकृति संभव।"
            st.success(f"🟢 {elig_msg}")
        elif "650 से 699" in cibil_range or "New to Credit" in cibil_range:
            elig_msg = "मध्यम पात्रता — 6 महीने का बैंक स्टेटमेंट और बिजली बिल नाम मिलान अनिवार्य।"
            st.warning(f"🟡 {elig_msg}")
        else:
            elig_msg = "कम पात्रता — परिवार के किसी अच्छे CIBIL वाले सदस्य को Co-Applicant बनाएं या बिजली बिल उनके नाम ट्रांसफर करें।"
            st.error(f"🔴 {elig_msg}")

        # कोटेशन और डायरेक्ट WhatsApp HTML बटन (सही URL पाथ के साथ)
        today_date = datetime.now().strftime("%d-%m-%Y")
        c_name = customer_name.strip() if customer_name.strip() else "सम्माननीय ग्राहक"
        c_mob = customer_mobile.strip()

        wa_message = (
            f"*☀️ PM सूर्य घर योजना - सोलर कोटेशन (KKPCL)*\n"
            f"दिनांक: {today_date}\n"
            f"ग्राहक: {c_name}\n"
            f"⚡ क्षमता: {system_kw} kW ({panel_count} पैनल)\n"
            f"💰 कुल लागत: ₹{total_cost:,.0f}\n"
            f"🎁 कुल सरकारी सब्सिडी: ₹{total_subsidy:,.0f} (केंद्र ₹{central_subsidy:,.0f} + राज्य ₹{state_subsidy:,.0f})\n"
            f"🏦 शुद्ध लोन राशि: ₹{loan_amount:,.0f}\n"
            f"💳 मासिक EMI ({tenure_years} वर्ष): ₹{emi:,.2f}\n"
            f"💡 अनुमानित मासिक बिजली लाभ: ₹{monthly_savings:,.0f}\n"
            f"📞 संपर्क: Yogesh Ambade (+91-7828856009) | मोहला, छत्तीसगढ़"
        )
        encoded_wa = urllib.parse.quote(wa_message)
        clean_phone = "".join(filter(str.isdigit, c_mob))
        
        wa_base = "https://whatsapp.com"
        if len(clean_phone) == 10:
            wa_url = f"{wa_base}?phone=91{clean_phone}&text={encoded_wa}"
        else:
            wa_url = f"{wa_base}?text={encoded_wa}"

        dl_col1, dl_col2 = st.columns(2)
        with dl_col1:
            st.markdown(f'<a href="{wa_url}" target="_blank" class="wa-btn">📲 ग्राहक को WhatsApp पर भेजें</a>', unsafe_allow_html=True)
        with dl_col2:
            st.download_button(
                label="📥 कोटेशन स्लिप डाउनलोड करें",
                data=wa_message.replace("*", ""),
                file_name=f"KKPCL_Quotation_{c_name.replace(' ', '_')}.txt",
                mime="text/plain",
                use_container_width=True
            )

with tab2:
    st.subheader("📄 PM-सूर्य घर योजना एवं बैंक लोन हेतु आवश्यक दस्तावेज़")
    st.info("📌 **महत्वपूर्ण नियम:** आधार कार्ड, पैन कार्ड और बिजली बिल में ग्राहक का नाम और स्पेलिंग **100% एक समान** होनी चाहिए।")

    st.markdown("#### 1️⃣ अनिवार्य दस्तावेज़ (सभी ग्राहकों के लिए - 1 kW से 10 kW तक):")
    st.checkbox("✅ **आधार कार्ड (Aadhaar Card):** मोबाइल नंबर से लिंक होना अनिवार्य (OTP एवं e-KYC हेतु)")
    st.checkbox("✅ **पैन कार्ड (PAN Card):** बैंक लोन एवं CIBIL जाँच हेतु अनिवार्य")
    st.checkbox("✅ **ताज़ा CSPDCL बिजली बिल:** पिछले महीने का बिल (BP Number और नाम स्पष्ट हो)")
    st.checkbox("✅ **बैंक पासबुक / कैंसल चेक:** जिस खाते में सरकारी सब्सिडी आएगी (आधार/NPCI मैप्ड खाता)")
    st.checkbox("✅ **पासपोर्ट साइज फोटो:** आवेदक की 2 रंगीन फोटो")
    st.checkbox("✅ **घर के स्वामित्व का प्रमाण:** प्रॉपर्टी टैक्स रसीद / रजिस्ट्री की कॉपी / ग्राम पंचायत या नगर पालिका प्रमाणपत्र")

    st.markdown("#### 2️⃣ अतिरिक्त दस्तावेज़ (केवल 3 kW से ऊपर — 5 kW / 10 kW लोन के लिए):")
    st.checkbox("📑 **पिछले 6 महीने का बैंक स्टेटमेंट (Bank Statement)**")
    st.checkbox("📑 **आय प्रमाण (Income Proof):** पिछले 2 साल का ITR (व्यवसायी हेतु) या सैलरी स्लिप / फॉर्म-16 (नौकरीपेशा हेतु)")

    # ग्राहक को WhatsApp पर दस्तावेज़ लिस्ट भेजने और डाउनलोड करने के बटन
    doc_wa_text = (
        "*📋 PM सूर्य घर योजना एवं बैंक लोन हेतु आवश्यक दस्तावेज़ (KKPCL)*\n\n"
        "*1. अनिवार्य दस्तावेज़ (सभी के लिए):*\n"
        "• आधार कार्ड (मोबाइल नंबर लिंक होना ज़रूरी)\n"
        "• पैन कार्ड (PAN Card)\n"
        "• ताज़ा CSPDCL बिजली बिल (नाम आधार से मेल खाता हो)\n"
        "• बैंक पासबुक की कॉपी या कैंसल चेक\n"
        "• 2 पासपोर्ट साइज फोटो\n"
        "• घर के स्वामित्व का प्रमाण (टैक्स रसीद / रजिस्ट्री)\n\n"
        "*2. 3 kW से ऊपर के लोन हेतु अतिरिक्त दस्तावेज़:*\n"
        "• पिछले 6 महीने का बैंक स्टेटमेंट\n"
        "• पिछले 2 साल का ITR या सैलरी स्लिप\n\n"
        "📞 संपर्क: Yogesh Ambade (+91-7828856009) | KKPCL मोहला, छत्तीसगढ़"
    )
    encoded_doc_wa = urllib.parse.quote(doc_wa_text)
    doc_wa_url = f"https://whatsapp.com{encoded_doc_wa}"

    d_btn1, d_btn2 = st.columns(2)
    with d_btn1:
        st.markdown(f'<a href="{doc_wa_url}" target="_blank" class="wa-btn">📲 WhatsApp पर दस्तावेज़ सूची भेजें</a>', unsafe_allow_html=True)
    with d_btn2:
        st.download_button(
            label="📥 दस्तावेज़ सूची डाउनलोड करें",
            data=doc_wa_text.replace("*", ""),
            file_name="PM_Surya_Ghar_Documents_KKPCL.txt",
            mime="text/plain",
            use_container_width=True
        )

with tab3:
    st.subheader("🚀 PM-सूर्य घर योजना: आवेदन से सब्सिडी तक के 6 चरण")
    steps = [
        ("चरण 1: राष्ट्रीय पोर्टल पर रजिस्ट्रेशन", "pmsuryaghar.gov.in पर मोबाइल नंबर, राज्य (छत्तीसगढ़), और CSPDCL ग्राहक नंबर (BP Number) से पंजीकरण करें।"),
        ("चरण 2: CSPDCL तकनीकी स्वीकृति (Feasibility)", "बिजली विभाग (CSPDCL) द्वारा आपके कनेक्शन और लोड की जाँच कर ऑनलाइन स्वीकृति दी जाती है (3–7 दिन)।"),
        ("चरण 3: जन समर्थ पोर्टल पर बैंक लोन आवेदन", "jansamarth.in पर लॉग-इन कर अपनी पसंद की बैंक ब्रांच चुनें और दस्तावेज़ अपलोड कर लोन स्वीकृति (Sanction) प्राप्त करें।"),
        ("चरण 4: सोलर प्लांट इंस्टॉलेशन", "पंजीकृत वेंडर द्वारा छत पर ALMM/DCR प्रमाणित सोलर पैनल और इन्वर्टर लगाया जाता है।"),
        ("चरण 5: नेट-मीटरिंग और निरीक्षण", "CSPDCL अधिकारी साइट का निरीक्षण कर नेट-मीटर लगाते हैं और कमीशनिंग प्रमाणपत्र जारी करते हैं।"),
        ("चरण 6: बैंक खाते में सीधी सब्सिडी (DBT)", "कमीशनिंग रिपोर्ट अपलोड होने के 15–30 दिनों के भीतर केंद्र और राज्य सरकार की सब्सिडी सीधे ग्राहक के खाते में जमा हो जाती है।")
    ]
    for title, desc in steps:
        with st.expander(title, expanded=True):
            st.write(desc)

# फ़ुटर
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #333; font-size: 0.88rem;">
    <b>🏢 Kutumbakam Krishak Producer Company Limited (KKPCL)</b><br>
    📞 संपर्क करें: <b>Yogesh Ambade (+91-7828856009)</b> | मोहला, छत्तीसगढ़<br>
    <span style="font-size: 0.76rem; color: #666;">*नोट: यह कैलकुलेटर केवल अनुमानित सब्सिडी, बचत एवं बैंक EMI की जानकारी के लिए है।</span>
</div>
""", unsafe_allow_html=True)
