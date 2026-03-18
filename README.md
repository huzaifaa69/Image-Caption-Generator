# VisionVoice ✨
### AI-Powered Image Caption Generator

> Transform your images into descriptive stories with AI.

🔗 **[Live Demo](https://imgaes-caption-generator.streamlit.app/)**

---

## Overview

VisionVoice is a web app that uses a deep learning model to automatically generate natural language captions for any uploaded image. Built with Streamlit for the frontend and a Hugging Face Transformers model under the hood.

---

## Features

- Upload any JPG or PNG image
- Instant AI-generated captions using a pre-trained vision-language model
- Clean, dark-themed UI with a single-click experience
- Model is cached on first load for fast subsequent runs
- Docker support for containerized deployment

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Streamlit |
| ML Model | Hugging Face Transformers + PyTorch |
| Image Processing | Pillow |
| Containerization | Docker + Gunicorn + Uvicorn |
| Deployment | Streamlit Community Cloud |

---

## Getting Started

### Prerequisites

- Python 3.11+
- pip

### Local Setup

```bash
# Clone the repository
git clone https://github.com/your-username/visionvoice.git
cd visionvoice

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

The app will be available at `http://localhost:8501`.

### Run with Docker

```bash
# Build the image
docker build -t visionvoice .

# Run the container
docker run -p 8000:8000 visionvoice
```

---

## Project Structure

```
visionvoice/
├── app.py                 # Streamlit frontend
├── backend/
│   ├── model.py           # ImageCaptioner class
│   └── main.py            # FastAPI backend (optional)
├── requirements.txt
├── Dockerfile
└── README.md
```

---

## How It Works

1. User uploads an image via the Streamlit file uploader
2. The image is passed to the `ImageCaptioner` class in `backend/model.py`
3. A pre-trained vision-language model (e.g., BLIP or similar) processes the image
4. The generated caption is displayed in the UI

The model is loaded once and cached using `@st.cache_resource` to avoid reloading on every interaction.

---


## License

This project is open source and available under the [MIT License](LICENSE).
