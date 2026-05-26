# 🤖 GenSnap — AI-Driven Image Generation & Social Media Scheduling

> Generate stunning AI images from text prompts, write smart captions, analyse sentiment, and auto-post to Instagram & Telegram — all from one web dashboard.

---

## 📸 Screenshots

### 🏠 Landing Page
The hero page introduces GenSnap's core features with a clean, dark-themed UI.

![Landing Page](screenshots/landing_page.png)

### 📊 Dashboard
Central hub showing recent posts, platform connection status, and quick-action cards.

![Dashboard](screenshots/dashboard.png)

### 🎨 AI Image Generation
Enter a text prompt, pick platforms, set a schedule, and generate a 1080×1080 image instantly.

![Generate Image](screenshots/generate_image.png)

### 👁️ Post Preview & Caption Editor
Preview the generated image, edit captions, and confirm before posting or scheduling.

![Preview Post](screenshots/preview_post.png)

### 📈 Analytics Dashboard
Live charts for posting trends, platform split, and AI-powered caption sentiment analysis.

![Analytics](screenshots/analytics.png)

### 🧠 Sentiment Analysis — Model Charts

**Confusion Matrix**
![Sentiment Confusion Matrix](screenshots/01_sentiment_confusion_matrix.png)

**Sentiment Distribution**
![Sentiment Distribution](screenshots/02_sentiment_distribution.png)

**Confidence Scores**
![Confidence Scores](screenshots/03_sentiment_confidence_scores.png)

### ⏰ Best-Time Predictor — Model Charts

**Feature Importance**
![Feature Importance](screenshots/04_feature_importance.png)

**Best-Time Confusion Matrix**
![Best-Time Confusion Matrix](screenshots/05_besttime_confusion_matrix.png)

**Training Data Distribution**
![Training Data Distribution](screenshots/06_training_data_distribution.png)

### 📅 Posting Activity Charts

**Posts — Last 14 Days**
![Posts Last 14 Days](screenshots/07_posts_last_14_days.png)

**Platform Split**
![Platform Split](screenshots/08_platform_split.png)

**Posts by Hour of Day**
![Posts by Hour](screenshots/09_posts_by_hour.png)

**Model Accuracy Gauge**
![Model Accuracy](screenshots/10_model_accuracy_gauge.png)

---

## ✨ Features

| Feature | Description |
|---|---|
| 🎨 **AI Image Generation** | Generates 1080×1080 images from text prompts via [Pollinations.ai](https://pollinations.ai) (free, no key needed) |
| 🖼️ **Image Upload & Edit** | Upload your own images with a built-in canvas editor (crop, filter, draw) |
| ✍️ **AI Caption Generator** | Google Gemini Vision analyses the image and writes 5 caption styles: Engaging, Professional, Storytelling, Minimal, Funny |
| #️⃣ **Auto Hashtag Generator** | Keyword-based hashtag engine generates up to 20 relevant hashtags |
| 🧠 **Sentiment Analyser** | DistilBERT NLP model scores caption sentiment (Positive / Neutral / Negative) with confidence |
| ⏰ **Best-Time Predictor** | RandomForest ML model predicts the top 3 optimal posting times based on engagement patterns |
| 📅 **Post Scheduler** | Schedule posts to exact date + time using APScheduler; runs in the background |
| 📱 **Instagram Posting** | Auto-posts images (single or album) to Instagram via `instagrapi` |
| ✈️ **Telegram Posting** | Sends images with captions to any Telegram chat/channel via Bot API |
| 📊 **Analytics Dashboard** | Live Chart.js charts: posting trends, platform split, sentiment breakdown |
| 🔐 **User Auth** | Register / Login / Forgot Password with email reset links |
| 🌙 **Dark UI** | Responsive dark-themed Bootstrap 5 interface |

---

## 🏗️ Tech Stack

**Backend**
- Python 3.10+
- Flask — web framework
- APScheduler — background job scheduling
- SQLite — database (via `sqlite3`)
- `instagrapi` — Instagram automation
- `python-telegram-bot` — Telegram Bot API

**AI / ML**
- [Pollinations.ai](https://pollinations.ai) — free text-to-image API
- Google Gemini Vision (`google-genai`) — AI caption generation
- HuggingFace Transformers — DistilBERT sentiment analysis
- scikit-learn RandomForestClassifier — best-time prediction

**Frontend**
- Bootstrap 5 + custom dark CSS
- Chart.js 4 — analytics charts
- Font Awesome 6 — icons
- Vanilla JS canvas editor

---

## 📁 Project Structure

```
GenSnap/
├── app.py                    # Flask app — all routes & scheduler
├── models.py                 # SQLite ORM (User, ScheduledPost)
├── image_generator.py        # Pollinations.ai image generation
├── caption_generator.py      # Gemini Vision caption generation
├── hashtag_generator.py      # Keyword-based hashtag engine
├── sentiment_analyzer.py     # DistilBERT sentiment analysis
├── post_time_predictor.py    # RandomForest best-time predictor
├── instagram_bot.py          # Instagram posting via instagrapi
├── telegram_bot.py           # Telegram posting via Bot API
├── generate_report_charts.py # Generates ML report charts
├── best_time_model.pkl       # Trained RandomForest model
│
├── templates/                # Jinja2 HTML templates
│   ├── base.html
│   ├── index.html
│   ├── dashboard.html
│   ├── generate_image.html
│   ├── upload_image.html
│   ├── preview_post.html
│   ├── analytics.html
│   ├── scheduled_posts.html
│   ├── connect_telegram.html
│   ├── update_instagram.html
│   ├── login.html / register.html
│   └── forgot_password.html / reset_password.html
│
├── static/
│   └── style.css             # Dark theme CSS
│
├── generated_images/         # AI-generated images (per user)
├── uploaded_images/          # User-uploaded images (per user)
├── screenshots/              # UI & model chart screenshots
├── .env.example              # Environment variable template
└── run.bat                   # Windows one-click launcher
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/Prateeksha05/GENSNAP-AN-AI-DRIVEN-SYSTEM-FOR-AUTOMATED-IMAGE-GENERATION-AND-SOCIAL-MEDIA-SCHEDULING-.git
cd GENSNAP-AN-AI-DRIVEN-SYSTEM-FOR-AUTOMATED-IMAGE-GENERATION-AND-SOCIAL-MEDIA-SCHEDULING-
```

### 2. Create a virtual environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install flask apscheduler instagrapi pillow requests scikit-learn transformers torch google-genai werkzeug
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and fill in your keys:

```bash
copy .env.example .env   # Windows
cp .env.example .env     # macOS/Linux
```

```env
HUGGINGFACE_TOKEN=hf_your_token_here
GEMINI_API_KEY=your_gemini_key_here
SECRET_KEY=any_random_secret_string
```

| Variable | Where to get it | Required |
|---|---|---|
| `HUGGINGFACE_TOKEN` | [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) | Optional (for HF models) |
| `GEMINI_API_KEY` | [aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey) | For AI captions |
| `SECRET_KEY` | Any random string | Yes |

> **Note:** Image generation uses [Pollinations.ai](https://pollinations.ai) which is completely free and requires no API key.

### 5. Run the app

```bash
python app.py
```

Or on Windows, double-click `run.bat`.

Open your browser at **http://localhost:5000**

---

## 📱 Connecting Platforms

### Instagram
1. Go to **Dashboard → Update Instagram Session**
2. Enter your Instagram username and password
3. A `session.json` file is saved locally (never committed to git)

### Telegram
1. Create a bot via [@BotFather](https://t.me/BotFather) and copy the token
2. Get your Chat ID from [@userinfobot](https://t.me/userinfobot)
3. Go to **Dashboard → Connect Telegram** and enter your Chat ID
4. Update `telegram_config.json` with your bot token (or set via the UI)

---

## 🧠 ML Models

### Sentiment Analyser
- **Model:** `distilbert-base-uncased-finetuned-sst-2-english`
- **Source:** HuggingFace Transformers
- **Size:** ~67MB (downloads once on first run)
- **Output:** POSITIVE / NEUTRAL / NEGATIVE + confidence score

### Best-Time Predictor
- **Model:** RandomForestClassifier (100 trees)
- **Features:** day of week, caption length, hashtag count, emoji presence, platform
- **Target:** best hour of day (0–23)
- **Training data:** 600+ synthetic samples based on Instagram engagement research + real user post history
- **Saved to:** `best_time_model.pkl`

---

## 🔒 Security Notes

- Credentials (`session.json`, `telegram_config.json`, `.env`) are excluded from git via `.gitignore`
- Passwords are hashed with SHA-256
- Password reset uses time-limited tokens (1 hour expiry)
- File uploads are validated for allowed extensions and size (16MB max)

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you'd like to change.

---

## 📄 License

This project is for academic and educational purposes.

---

*Built with ❤️ using Flask, Gemini AI, and HuggingFace Transformers*
