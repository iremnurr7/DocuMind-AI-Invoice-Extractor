import streamlit as st
import google.generativeai as genai
import pandas as pd
import json
import io

# --- PAGE CONFIG ---
st.set_page_config(page_title="DocuMind | AI Invoice Extractor", page_icon="🧾", layout="wide")

# --- API SETUP ---
# GitHub'daki kodda şifre açık olmaz. Kullanıcıdan secrets.toml veya input ister.
try:
    if "gemini_api_key" in st.secrets:
        api_key = st.secrets["gemini_api_key"]
        genai.configure(api_key=api_key)
    else:
        # Eğer secrets yoksa, kullanıcıdan arayüzde girmesini isteyelim (Demo için harika olur)
        st.warning("⚠️ Please enter your Google Gemini API Key in the sidebar to proceed.")
        st.stop()
except Exception as e:
    st.error(f"API Connection Error: {e}")
    st.stop()

# --- MODEL SELECTION ---
def get_gemini_response(image_parts, prompt):
    # Try accessible models
    models = ["models/gemini-1.5-flash", "models/gemini-1.5-pro", "models/gemini-pro-vision"]
    for model_name in models:
        try:
            model = genai.GenerativeModel(model_name)
            response = model.generate_content([prompt, image_parts[0]])
            return response.text
        except:
            continue
    return "Error: No suitable model found."

# --- SESSION STATE ---
if "all_invoices" not in st.session_state:
    st.session_state.all_invoices = []

# --- SIDEBAR (API KEY INPUT FOR USERS) ---
with st.sidebar:
    st.title("⚙️ Settings")
    st.markdown("To run this app, you need a Google Gemini API Key.")
    # Kullanıcı şifresini buraya girecek
    user_api_key = st.text_input("Enter API Key", type="password")
    if user_api_key:
        genai.configure(api_key=user_api_key)
        st.success("API Key saved!")

# --- MAIN INTERFACE ---
st.title("🧾 DocuMind: Intelligent Invoice to Excel Converter")
st.markdown("Extract structured data from **PDFs, Images, and Receipts** using Google Gemini AI.")

col1, col2 = st.columns([1, 1.5])

with col1:
    st.subheader("1. Upload Invoice")
    uploaded_file = st.file_uploader("Upload Image (JPG, PNG)", type=["jpg", "png", "jpeg"])

    if uploaded_file is not None:
        st.image(uploaded_file, caption="Preview", width=300)
        
        if st.button("➕ Process & Add to List"):
            if not user_api_key and "gemini_api_key" not in st.secrets:
                 st.error("Please enter an API Key first!")
            else:
                with st.spinner("AI is analyzing the document..."):
                    try:
                        image_parts = [{"mime_type": uploaded_file.type, "data": uploaded_file.getvalue()}]
                        prompt = """
                        Extract invoice data strictly in JSON format.
                        Fields: Date (YYYY-MM-DD), Vendor_Name, Total_Amount (Numeric), Tax_Amount, Invoice_Number, Currency.
                        No markdown.
                        """
                        res = get_gemini_response(image_parts, prompt)
                        clean_json = res.replace("```json", "").replace("```", "").strip()
                        if clean_json.startswith("json"): clean_json = clean_json[4:]
                        data = json.loads(clean_json)
                        
                        st.session_state.all_invoices.append(data)
                        st.success(f"✅ Processed: {data.get('Vendor_Name')}")
                    except Exception as e:
                        st.error(f"Error: {e}")

    if st.button("🗑️ Clear List"):
        st.session_state.all_invoices = []
        st.rerun()

with col2:
    st.subheader("2. Export Data")
    if len(st.session_state.all_invoices) > 0:
        df = pd.DataFrame(st.session_state.all_invoices)
        st.dataframe(df, use_container_width=True)
        
        buffer = io.BytesIO()
        with pd.ExcelWriter(buffer, engine='xlsxwriter') as writer:
            df.to_excel(writer, index=False)
        
        st.download_button("📥 Download Excel Report", buffer, "invoice_report.xlsx", "application/vnd.ms-excel", type="primary")
    else:
        st.info("Waiting for uploads...")