# 🎥 YouTube Summarizer

An AI-powered YouTube video summarizer that extracts the content of a YouTube video and generates a concise summary, helping users understand long videos without watching the entire video.

## 🚀 Features

* 🎥 YouTube video input
* 📝 Transcript/content extraction
* 🤖 AI-powered summarization
* 📌 Concise and easy-to-read summaries
* ⚡ Fast processing
* 🖥️ Simple and user-friendly interface
* 🔐 API keys managed using environment variables

## 🧠 How It Works

```text
YouTube Video
      ↓
Extract Video Content / Transcript
      ↓
Process Text
      ↓
AI / LLM
      ↓
Generate Summary
      ↓
Display Summary
```

## 🛠️ Tech Stack

The project uses AI and software-development technologies to process YouTube content and generate summaries.

### AI / Machine Learning

* Large Language Models (LLMs)
* Natural Language Processing (NLP)
* AI-powered text summarization

### Backend

* Python

### Frontend / UI

* Stremlit

### APIs / Libraries

* YouTube transcript/API 
* GEMINI_API_KEY


## 📂 Project Structure

```text
YouTube-Summarizer/
│
├── app/
│   ├── ...
│
├── frontend/
│   ├── ...
│
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── ...
```

> The structure above is an example. Update it to match your actual project structure.

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YouTube-Summarizer.git
cd YouTube-Summarizer
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file:

```env
YOUR_API_KEY=your_api_key_here
```

Use the actual variable names required by your project.

**Never upload `.env` or real API keys to GitHub.**

### 5. Run the application

Use the command appropriate for your project.

For example:

```bash
python app.py
```

or:

```bash
streamlit run app.py
```

or:

```bash
uvicorn app.main:app --reload
```

## 💡 Example

The user provides a YouTube URL:

```text
https://www.youtube.com/watch?v=example
```

The application:

1. Extracts the available video transcript/content.
2. Processes the text.
3. Sends the relevant content to the AI model.
4. Generates a concise summary.
5. Displays the summary to the user.

## 🎯 Use Cases

This project can be useful for:

* Students studying from educational videos
* Developers learning from technical tutorials
* Researchers reviewing long-form content
* Professionals quickly reviewing presentations
* Anyone who wants to understand a video quickly

## 🔮 Future Improvements

* Support for longer videos
* Chapter-wise summaries
* Key-point extraction
* Timestamp-based summaries
* Multiple summary lengths
* Question answering over the video
* Multi-language support
* Download summaries as PDF or Markdown
* RAG-based video question answering
* Voice/audio-based summarization
* Deployment as a public web application

## 🔒 Security

API keys and other sensitive credentials should be stored using environment variables.

Do not commit:

```text
.env
API keys
passwords
access tokens
private credentials
```

Use `.env.example` to show required environment variables without exposing their values.

## 📌 Project Status

🚧 **Active Development**

The core YouTube summarization workflow is implemented, with additional improvements and production enhancements planned.

## 👩‍💻 Author

**Sujana Mitta**

Computer Science & Engineering
Rajiv Gandhi University of Knowledge Technologies

### Interests

* Artificial Intelligence
* Machine Learning
* Generative AI
* AI Agents
* Natural Language Processing
* Full-Stack Development

## ⭐ Project Goal

The goal of this project is to use AI and Natural Language Processing to make long-form YouTube content easier and faster to understand.
