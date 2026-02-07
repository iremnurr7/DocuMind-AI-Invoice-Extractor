# 🧾 DocuMind: AI-Powered Invoice to Excel Converter

**DocuMind** is an intelligent automation tool designed to eliminate manual data entry in accounting workflows. It uses **Google Gemini 1.5 Flash (Vision)** to extract structured data from unstructured invoice images and receipts, exporting them directly into clean Excel reports.

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Gemini AI](https://img.shields.io/badge/Google%20Gemini%20AI-8E75B2?style=for-the-badge&logo=googlebard&logoColor=white)

## 🚀 Key Features

* **Multimodal AI Analysis:** Uses Computer Vision (OCR) to read complex layouts, handwritten notes, and receipts.
* **Batch Processing:** Upload multiple invoices one by one; the system compiles them into a single session.
* **Auto-Excel Export:** Downloads a consolidated `.xlsx` report with properly formatted columns (Date, Vendor, Tax, Total, etc.).
* **No Regex/Templates:** Unlike traditional OCR, it doesn't need template rules. It "understands" the document context.

## 🛠️ Tech Stack

* **Frontend:** Streamlit
* **AI Engine:** Google Gemini 1.5 Flash / Pro Vision
* **Data Handling:** Pandas
* **Export Engine:** XlsxWriter

## 📦 How to Run

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/iremnurr7/documind.git](https://github.com/iremnurr7/documind.git)
    cd documind
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the app:**
    ```bash
    streamlit run documind.py
    ```

4.  **Enter API Key:**
    The app will ask for your Google Gemini API Key in the sidebar settings.

## 📸 Screenshots

*(You can add a screenshot of your app here later)*

## 🤝 Freelance Services

I build custom AI automation tools for businesses.
**Check out my services on Fiverr:** [https://www.fiverr.com/s/995EQxd](https://www.fiverr.com/s/995EQxd)

---
*Developed by İrem Nur*