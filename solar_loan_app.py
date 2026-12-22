import streamlit as st
import os

st.set_page_config(page_title="PM सूर्य घर योजना - KKPCL सोलर कैलकुलेटर", page_icon="☀️", layout="centered")

# PM सूर्य घर थीम बैकग्राउंड और कार्ड स्टाइल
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

# सबसे ऊपर लोगो, कंपनी का नाम और मोबाइल नंबर दिखाना (मोहला लोकेशन के साथ)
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
        <p style="margin: 2px 0 0 0; color: #444; font-size: 0.92rem;"><b>Authorized Solar Financing & PM-Surya Ghar Facilitation Desk</b></p>
        <p style="margin: 4px 0 0 0; color: #d84315; font-size: 0.95rem; font-weight: bold;">📞 संपर्क सूत्र: Yogesh Ambade (+91-7646887399) | मोहला, छत्तीसगढ़</p>
    </div>
    """, unsafe_allow_html=True)

# योजना बैनर
st.markdown("""
<div class="solar-banner">
    <h1>☀️ PM सूर्य घर : मुफ्त बिजली योजना (छत्तीसगढ़)</h1>
    <p>रूफटॉप सोलर सब्सिडी (केंद्र + राज्य) एवं बैंक लोन EMI कैलकुलेटर</p>
</div>
""", unsafe_allow_html=True)

# इनपुट बॉक्स
col_in1, col_in2 = st.columns(2)
with col_in1:
    system_kw = st.selectbox("⚡ सोलर सिस्टम क्षमता चुनें (kW में):", [1, 2, 3, 5, 10])
with col_in2:
    total_cost = st.number_input("💰 प्रोजेक्ट की कुल लागत (₹ में):", min_value=50000, value=190000, step=5000)

interest_rate = st.slider("🏦 बैंक ब्याज दर (% प्रति वर्ष):", min_value=6.0, max_value=15.0, value=7.0, step=0.25)
tenure_years = st.slider("📅 लोन की अवधि (साल में):", min_value=1, max_value=10, value=5)

# केंद्र + छत्तीसगढ़ राज्य सब्सिडी गणना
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

# रिजल्ट दिखाना
if st.button("☀️ EMI और कुल सरकारी सब्सिडी कैलकुलेट करें"):
    st.subheader("📊 सरकारी सब्सिडी विवरण (Subsidy Breakdown)")
    col1, col2, col3 = st.columns(3)
    col1.metric("केंद्र सरकार सब्सिडी", f"₹ {central_subsidy:,.0f}")
    col2.metric("छत्तीसगढ़ राज्य सब्सिडी", f"₹ {state_subsidy:,.0f}")
    col3.metric("कुल सब्सिडी (Total)", f"₹ {total_subsidy:,.0f}")
    
    st.divider()
    st.info(f"🏦 **शुद्ध बैंक लोन राशि (सब्सिडी घटाने के बाद):** ₹ {loan_amount:,.0f}")
    st.success(f"💳 **अनुमानित मासिक EMI ({tenure_years} वर्ष के लिए):** ₹ {emi:,.2f} प्रति माह")

# नीचे संपर्क विवरण (फ़ुटर - मोहला लोकेशन के साथ)
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #333; font-size: 0.9rem;">
    <b>🏢 Kutumbakam Krishak Producer Company Limited (KKPCL)</b><br>
    📞 संपर्क करें: <b>Yogesh Ambade (+91-7646887399)</b> | मोहला, छत्तीसगढ़
</div>
""", unsafe_allow_html=True)
