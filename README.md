# 📄 Resume Optimizer AI

> An AI-powered Streamlit app that optimizes your resume for any job role — boost ATS scores, rewrite content, generate cover letters, and enhance your LinkedIn profile, all in one place.

---

## 📌 Project Overview

**Resume Optimizer AI** is a single-page Streamlit application that helps job seekers tailor their resumes to specific job descriptions using OpenAI's GPT models. Upload your resume (PDF or TXT), paste a job description, and let the AI handle the rest — from ATS compatibility scoring to full resume rewriting and cover letter generation.

The app also includes a **demo mode** that works without an API key, making it easy to explore and test locally.

---

## ✨ Features

- 📂 **PDF & TXT Resume Upload** — Parse and extract resume text from `.pdf` or `.txt` files
- 📊 **ATS Score Analysis** — Keyword-based scoring that shows how well your resume matches a job description, with matched and missing keyword counts
- ✍️ **AI Resume Optimization** — Rewrites your resume with job-relevant keywords, strong action verbs, and quantifiable achievements using `gpt-4o-mini`
- 💌 **Cover Letter Generator** — Produces a tailored, professional cover letter based on your resume and the target job description
- 🔗 **LinkedIn Profile Optimizer** — Generates an optimized LinkedIn headline, About section, and key skills list from your resume
- 📥 **Download Outputs** — Download the optimized resume and cover letter as `.txt` files directly from the app
- 🕓 **Version History** — Tracks ATS scores and timestamps across optimization runs within a session
- 🧪 **Demo Mode** — Falls back to sample output automatically when no OpenAI API key is provided

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **UI / Frontend** | [Streamlit](https://streamlit.io/) `1.28.0` |
| **AI / LLM** | [OpenAI API](https://platform.openai.com/) — `gpt-4o-mini` |
| **PDF Parsing** | [PyPDF2](https://pypi.org/project/PyPDF2/) `3.0.1` |
| **Environment Config** | [python-dotenv](https://pypi.org/project/python-dotenv/) `1.0.0` |
| **Language** | Python 3.8+ |

---

## 📁 Project Structure

```
resume_optimizer/
├── app.py                        # Main Streamlit app — UI, sidebar, session state
├── requirements.txt              # Python dependencies
├── .env                          # API key config (not committed)
├── utils/
│   ├── parser.py                 # PDF and TXT resume parsing (PyPDF2)
│   ├── ats_scoring.py            # Keyword-based ATS score calculator
│   ├── optimization.py           # OpenAI calls — resume rewrite, cover letter, LinkedIn
│   └── download.py               # Streamlit download button helpers
└── templates/
    ├── resume_template.txt       # Resume template (extendable)
    └── cover_letter_template.txt # Cover letter template (extendable)
```

---

## 🖼️ Demo

> 📸 *Add your screenshots or a GIF walkthrough here*

```
[ Screenshot: Resume upload + Job description input ]
[ Screenshot: ATS Score metric with matched/missing keywords ]
[ Screenshot: Optimized resume output ]
[ Screenshot: Generated cover letter ]
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- An [OpenAI API key](https://platform.openai.com/api-keys) *(optional — app runs in demo mode without it)*

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/your-username/resume-optimizer-ai.git
cd resume-optimizer-ai

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Add your OpenAI API key
cp .env.example .env
# Open .env and paste your key
```

### Environment Variables

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

> ⚠️ If `OPENAI_API_KEY` is missing or left blank, the app automatically runs in **Demo Mode** and returns sample outputs.

### Run the App

```bash
streamlit run app.py
```

Then open your browser at `http://localhost:8501`

---

## 🧠 How It Works

```
1. Upload Resume (PDF / TXT)
        ↓
2. Paste Job Description
        ↓
3. ATS Score is calculated
   (keyword overlap between resume and JD)
        ↓
4. Click "Optimize Resume"
   → GPT rewrites resume with JD-relevant keywords,
     action verbs, and quantifiable achievements
        ↓
5. (Optional) Generate Cover Letter
   → GPT crafts a tailored letter from resume + JD
        ↓
6. (Optional) Optimize LinkedIn
   → GPT creates headline, About section, and skills
        ↓
7. Download outputs as .txt files
```

---

## ⚙️ ATS Scoring Logic

The ATS score is calculated in `utils/ats_scoring.py` using simple keyword overlap:

```python
score = (matched_keywords / total_job_keywords) * 100
```

- Extracts all words from the job description and resume using regex
- Computes the intersection (matched) and difference (missing) as sets
- Returns a score capped at 100, along with keyword counts

> 💡 **Note:** This is a lightweight, local scoring method — no external ATS API is used.

---

## 🔮 Future Improvements

- [ ] 📄 **DOCX support** — Parse `.docx` resumes in addition to PDF and TXT
- [ ] 🎨 **Formatted PDF/DOCX export** — Download outputs as properly formatted documents
- [ ] 📊 **Detailed keyword breakdown** — Show exactly which keywords are missing with context
- [ ] 🧾 **Resume scoring history persistence** — Save version history across sessions (e.g., with SQLite)
- [ ] 🌐 **Multi-language support** — Optimize resumes in languages other than English
- [ ] 🔒 **User authentication** — Let users save and manage multiple resumes
- [ ] 📱 **Improved mobile UI** — Better responsive layout for smaller screens

---

## 🤝 Contributing

Contributions are welcome! To get started:

1. Fork the repository
2. Create a new branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m 'Add your feature'`)
4. Push to your branch (`git push origin feature/your-feature`)
5. Open a Pull Request

Please follow the existing code style and include comments where relevant.

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Your Name**
- GitHub: [@your-username](https://github.com/your-username)
- LinkedIn: [your-linkedin](https://linkedin.com/in/your-linkedin)

---

> ⭐ If this project helped you land an interview, consider giving it a star!
