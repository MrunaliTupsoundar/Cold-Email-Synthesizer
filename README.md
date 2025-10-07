# 📧 Cold Email Synthesizer

Cold Email Synthesizer is an intelligent web-based tool that drastically speeds up the job application process. It generates highly personalized cold emails by intelligently synthesizing information extracted from a candidate's resume and a specific job description using a powerful AI model.

## 🌟 Features
- **PDF Resume Processing:** Upload a candidate's resume (PDF).
- **Job Description Analysis:** Input the specific job role and requirements.
- **AI-Driven Synthesis:** Uses an LLM (e.g., Gemini, OpenAI) to create tailored, persuasive outreach content.
- **Ready-to-Send Output:** Provides a polished email draft highlighting relevant skills.

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/MrunaliTupsoundar/Cold-Email-Synthesizer.git
cd Cold-Email-Synthesizer
```

### 2. Create a Virtual Environment (Recommended)
```bash
python -m venv venv
# Activate on Windows
venv\Scripts\activate
# Activate on macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

### 4. Run the Application
```bash
streamlit run main.py
```

## ⚙️ Configuration

- Create a `.env` file in the root directory and add your Gemini API key:
  ```
  GEMINI_API_KEY=your_api_key_here
  ```

## 📝 Usage

1. Upload your PDF resume.
2. Paste the job description.
3. Click "Generate" to receive a personalized cold email draft.

## 🛑 Stopping the Program & Deactivating the Virtual Environment

- **To stop the application:**  
  Press `Ctrl+C` in the terminal where Streamlit is running.

- **To deactivate the virtual environment:**  
  ```bash
  deactivate
  ```

---

Feel free to contribute or open issues for improvements!