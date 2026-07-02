<div align="center">

# 🌾 KisanAI – Intelligent Crop Disease Detection & Farmer Assistance Platform

### AI-Powered Smart Agriculture Solution using Computer Vision, Cloud AI, Multilingual Translation, and Voice Assistance

<p align="center">

An intelligent agriculture platform that empowers farmers to detect crop diseases from leaf images, receive AI-driven treatment recommendations, translate results into multiple Indian languages, and access voice-based guidance for improved accessibility.

</p>

<p align="center">

<img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white">

<img src="https://img.shields.io/badge/Streamlit-Web%20Application-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white">

<img src="https://img.shields.io/badge/AWS-Rekognition-FF9900?style=for-the-badge&logo=amazonaws">

<img src="https://img.shields.io/badge/Google-Translate-4285F4?style=for-the-badge&logo=googletranslate">

<img src="https://img.shields.io/badge/Text--to--Speech-gTTS-success?style=for-the-badge">

<img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge">

</p>

</div>

---

# 📖 Overview

Agriculture remains the backbone of many economies, yet early identification of crop diseases continues to be a significant challenge, particularly for small-scale farmers with limited access to agricultural experts. Delayed diagnosis often results in reduced crop yield, increased production costs, and substantial financial losses.

**KisanAI** is an AI-powered Smart Agriculture platform designed to assist farmers by automatically detecting crop diseases from leaf images using cloud-based computer vision techniques. The system enhances accessibility by translating diagnosis and treatment recommendations into multiple Indian languages and providing optional voice guidance, making agricultural intelligence available even to users with limited literacy.

The application demonstrates the integration of Computer Vision, Cloud AI, Natural Language Processing, and Voice Technology into a unified, user-friendly agricultural solution.

---

# 🎯 Objectives

- Detect crop diseases from leaf images using AI.
- Assist farmers with early disease identification.
- Generate treatment recommendations.
- Provide multilingual support for regional accessibility.
- Deliver voice-based guidance using text-to-speech technology.
- Demonstrate scalable cloud-based AI integration.

---

# ✨ Key Features

## 🌿 Intelligent Crop Disease Detection

The application analyzes uploaded crop leaf images using a hybrid detection pipeline combining AWS Rekognition with custom image-processing techniques.

Disease indicators include:

- Leaf Blight
- Rust
- Powdery Mildew
- Leaf Spot
- Yellowing
- Browning
- Nutrient Deficiency Symptoms

---

## ☁️ Cloud-Based Computer Vision

The system utilizes **Amazon Rekognition** to identify visual disease characteristics from crop images.

Additional pixel-level color analysis improves disease detection by identifying subtle symptoms that may not be captured through generic object recognition alone.

---

## 🌍 Multilingual Support

Diagnosis results are automatically translated into multiple Indian languages, improving accessibility for regional farmers.

Supported languages include:

- English
- Hindi
- Tamil
- Telugu
- Kannada
- Bengali
- Marathi

---

## 🔊 Voice Assistance

To improve usability for farmers with limited reading ability, translated recommendations can be converted into speech using Google Text-to-Speech.

Voice output includes:

- Disease diagnosis
- Treatment recommendations
- Preventive measures

---

## 🌱 Treatment Recommendation System

The application provides practical agricultural guidance including:

- Disease identification
- Recommended treatments
- Preventive measures
- Crop management suggestions

---

## 💻 Interactive Web Application

Developed using **Streamlit**, the application provides an intuitive interface for:

- Image upload
- Disease prediction
- Language selection
- Voice playback
- Recommendation display

---

# 🏗 System Workflow

```text
Crop Leaf Image
        │
        ▼
 Streamlit Web Application
        │
        ▼
 AWS Rekognition Analysis
        │
        ▼
 Pixel-Level Color Analysis
        │
        ▼
 Disease Detection
        │
        ▼
 Treatment Recommendation
        │
        ▼
 Google Translate
        │
        ▼
 Selected Regional Language
        │
        ▼
 Google Text-to-Speech
        │
        ▼
 Voice Guidance for Farmers
```

---

# ⚙ Technology Stack

| Category | Technologies |
|------------|-------------|
| Programming Language | Python |
| Web Framework | Streamlit |
| Cloud AI | AWS Rekognition |
| Computer Vision | Pillow, NumPy |
| Translation | deep-translator (Google Translate) |
| Voice Assistance | gTTS |
| Cloud SDK | boto3 |
| Environment Management | python-dotenv |
| Version Control | Git & GitHub |

---

# 🌾 Supported Crops

- Rice
- Wheat
- Maize
- Tomato
- Potato
- Cotton
- Sugarcane

---

# 🌐 Supported Languages

- English
- Hindi
- Tamil
- Telugu
- Kannada
- Bengali
- Marathi

---

# 📂 Repository Structure

```text
KisanAI/
│
├── app.py
├── disease_detector.py
├── translator.py
├── tts_engine.py
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/KisanAI.git
```

Navigate into the project

```bash
cd KisanAI
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

Install project dependencies

```bash
pip install -r requirements.txt
```

---

# 🔐 Environment Configuration

Create a local environment file

```bash
cp .env.example .env
```

Configure AWS credentials

```env
AWS_ACCESS_KEY_ID=YOUR_ACCESS_KEY
AWS_SECRET_ACCESS_KEY=YOUR_SECRET_KEY
AWS_REGION=ap-south-1
```

The application securely loads AWS credentials from environment variables and excludes sensitive information from version control.

---

# ▶ Running the Application

Launch the Streamlit application

```bash
streamlit run app.py
```

---

# ☁️ AI Processing Pipeline

| AI Component | Purpose |
|--------------|----------|
| AWS Rekognition | Crop Disease Detection |
| Pixel Color Analysis | Disease Symptom Enhancement |
| Google Translate | Multilingual Translation |
| Google Text-to-Speech | Voice Guidance |

---

# 💼 Engineering Skills Demonstrated

This project demonstrates practical expertise in:

- Computer Vision
- Cloud AI Integration
- AWS Rekognition
- Streamlit Web Development
- Image Processing
- Natural Language Processing
- Multilingual AI Applications
- Text-to-Speech Systems
- Cloud SDK Integration
- Secure Credential Management
- Modular Python Development
- AI-Powered Smart Agriculture Solutions

---

# 📈 Future Enhancements

- Deep Learning Disease Classification
- Mobile Application (Flutter)
- Offline Disease Detection
- Real-Time Camera Support
- Weather-Based Crop Advisory
- Fertilizer Recommendation Engine
- Pest Detection
- Crop Yield Prediction
- GPS-Based Farm Analytics
- Docker Deployment
- CI/CD Pipeline

---

# ⚠ Disclaimer

This project is intended for educational, research, and demonstration purposes.

The disease predictions and treatment recommendations generated by the application should be verified with certified agricultural experts before making farming decisions.

---

# 👨‍💻 Author

## **Md Arshad**

**Artificial Intelligence, Machine Learning, AWS Enthusiast**

### Areas of Interest

- Artificial Intelligence
- Computer Vision
- Cloud Computing
- Smart Agriculture
- Machine Learning
- Deep Learning
- Generative AI
- Python Development

---

<div align="center">

### ⭐ If you found this project useful, consider giving it a Star.

</div>
