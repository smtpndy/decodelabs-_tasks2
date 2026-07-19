# ✍️ AI Copywriting & Tone Transformer

> **Generate platform-specific, tone-perfect marketing copy in seconds — powered by Google Gemini AI.**

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35%2B-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-API-4285F4?logo=google&logoColor=white)](https://aistudio.google.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 📖 Project Overview

**AI Copywriting & Tone Transformer** is a Streamlit web application that leverages the power of **Google Gemini** to help marketers, entrepreneurs, and content creators instantly generate high-quality marketing copy — tailored to a specific **platform** (Instagram, LinkedIn, Email) and **tone** (Professional, Friendly, Funny, Persuasive).

Just describe your product, pick your target platform and desired tone, adjust the creativity level, and let Gemini do the heavy lifting.

---

## ✨ Features

| Feature | Details |
|---|---|
| 🤖 **AI-Powered Copy Generation** | Uses Google Gemini 1.5 Flash for fast, high-quality results |
| 🌐 **Platform-Specific Prompting** | Instagram (emojis + hashtags), LinkedIn (professional hook + CTA), Email (subject line + body) |
| 🎭 **4 Writing Tones** | Professional · Friendly · Funny · Persuasive |
| 🌡️ **Temperature Control** | Slider to tune creativity from focused (0.0) to highly creative (1.0) |
| ✅ **Input Validation** | Prevents empty form submission with clear error messages |
| 🔒 **Safe API Key Handling** | API key loaded from `.env` — never hardcoded |
| 📋 **Copy to Clipboard** | Select-all text area for quick copying |
| ⬇️ **Download as TXT** | One-click download of generated copy as a `.txt` file |
| ⚠️ **Graceful Error Handling** | Friendly messages for API failures |
| 💎 **Modern Dark UI** | Glassmorphism design with gradient accents |

---

## 🗂️ Folder Structure

```
AI-Copywriting-Tone-Transformer/
│
├── app.py              # Main Streamlit application (all logic here)
├── requirements.txt    # Python dependencies
├── .env.example        # Template for environment variables
├── .gitignore          # Files excluded from version control
└── README.md           # Project documentation
```

---

## 🚀 Installation

Follow these steps to get the app running locally.

### Prerequisites
- Python 3.9 or higher
- A free Google Gemini API key → [Get yours here](https://aistudio.google.com/app/apikey)

---

### Step 1 — Clone the Repository

```bash
git clone https://github.com/your-username/AI-Copywriting-Tone-Transformer.git
cd AI-Copywriting-Tone-Transformer
```

---

### Step 2 — Create a Virtual Environment

```bash
# Create the virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

---

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Step 4 — Configure Your API Key

Copy the example `.env` file and add your key:

```bash
# Copy the template
cp .env.example .env
```

Open `.env` and replace the placeholder:

```env
GOOGLE_API_KEY=your_actual_gemini_api_key_here
```

> 🔑 **Get a free API key at:** https://aistudio.google.com/app/apikey

---

### Step 5 — Run the App

```bash
streamlit run app.py
```

The app will open automatically in your browser at **http://localhost:8501** 🎉

---

## 🎮 Usage

1. **Enter your Product Name** — e.g., `GlowBoost Vitamin C Serum`
2. **Describe your Product** — key features, benefits, target audience
3. **Choose a Platform** — Instagram, LinkedIn, or Email
4. **Select a Tone** — Professional, Friendly, Funny, or Persuasive
5. **Adjust Temperature** — lower for focused copy, higher for creative flair
6. **Click "✨ Generate Copy"** — Gemini crafts your copy in seconds
7. **Copy or Download** — use the copy area or download as `.txt`

---

## 🖼️ Screenshots

> _Screenshots coming soon — run the app locally to see the full experience!_

<!-- Replace the placeholders below with actual screenshots -->

| Input Form | Generated Output |
|---|---|
| ![Input Form](screenshots/input_form.png) | ![Output](screenshots/output.png) |

---

## 🌡️ Temperature Guide

| Value | Behavior |
|---|---|
| `0.0 – 0.3` | Focused, predictable, safe copy |
| `0.4 – 0.6` | Balanced creativity and clarity |
| `0.7 – 0.9` | More creative, varied phrasing |
| `1.0` | Highly experimental, unexpected results |

---

## 🛡️ Environment Variables

| Variable | Required | Description |
|---|---|---|
| `GOOGLE_API_KEY` | ✅ Yes | Your Google Gemini API key |

---

## 🧱 Tech Stack

- **[Python](https://www.python.org/)** — Core language
- **[Streamlit](https://streamlit.io/)** — Web app framework
- **[Google Generative AI SDK](https://pypi.org/project/google-generativeai/)** — Gemini API client
- **[python-dotenv](https://pypi.org/project/python-dotenv/)** — `.env` file loader

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'Add some feature'`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

Built with ❤️ using **Streamlit** and **Google Gemini**

---

> ⭐ If you found this project helpful, please consider giving it a star on GitHub!
