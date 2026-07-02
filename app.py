"""
KisanAI — Crop Disease Detector for Indian Farmers
-----------------------------------------------------
A Streamlit app that lets a farmer upload a photo of a crop leaf and
receive an AI-generated disease diagnosis, translated into one of
several Indian languages, with an optional spoken audio version.

Pipeline:
1. Image is analyzed with AWS Rekognition + pixel-level color heuristics
   (see disease_detector.py) to identify likely disease signals.
2. The diagnosis and recommendation are translated into the selected
   language (see translator.py).
3. The translated result can optionally be read aloud (see tts_engine.py).

AWS credentials are read from environment variables via python-dotenv
(see disease_detector.py) and are never hardcoded in source.
"""

import streamlit as st
from PIL import Image
import io
from disease_detector import detect_crop_disease
from translator import translate_full_report
from tts_engine import text_to_speech

st.set_page_config(
    page_title="KisanAI — Crop Disease Detector",
    page_icon="🌿",
    layout="centered"
)

st.markdown("""
<style>
    .main { background-color: #f0f7ee; }
    .title-box {
        background: linear-gradient(135deg, #2d6a4f, #52b788);
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        color: white;
        margin-bottom: 20px;
    }
    .result-box {
        background: white;
        padding: 20px;
        border-radius: 12px;
        border-left: 5px solid #52b788;
        margin: 10px 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }
    .disease-alert {
        background: #fff3cd;
        padding: 20px;
        border-radius: 12px;
        border-left: 5px solid #ff6b35;
        margin: 10px 0;
    }
    .healthy-box {
        background: #d8f3dc;
        padding: 20px;
        border-radius: 12px;
        border-left: 5px solid #2d6a4f;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="title-box">
    <h1>🌿 KisanAI</h1>
    <p style="font-size:18px;">Crop Disease Detector for Indian Farmers</p>
    <p style="font-size:14px;">Powered by AWS Rekognition + Google Translate + Google TTS</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.title("⚙️ Settings")

language = st.sidebar.selectbox(
    "🗣️ Select Your Language",
    ["Hindi", "Tamil", "Telugu", "Kannada", "Bengali", "Marathi", "English"],
    index=0
)

enable_audio = st.sidebar.checkbox("🔊 Enable Voice Output", value=True)

st.sidebar.markdown("---")
st.sidebar.markdown("### 📋 How to Use")
st.sidebar.markdown("""
1. 📸 Upload a crop leaf photo  
2. 🤖 AI detects disease  
3. 🌐 Result in your language  
4. 🔊 Listen to the diagnosis  
""")

st.sidebar.markdown("---")
st.sidebar.markdown("### 🌾 Supported Crops")
st.sidebar.markdown("Rice • Wheat • Tomato • Potato • Maize • Cotton • Sugarcane")

st.markdown("### 📸 Upload Crop Leaf Image")
uploaded_file = st.file_uploader(
    "Take a photo of the affected leaf and upload it",
    type=["jpg", "jpeg", "png", "webp"],
    help="Best results with clear, close-up photos of leaves"
)

if uploaded_file:

    image_bytes = uploaded_file.read()

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("**📷 Uploaded Image**")
        image = Image.open(io.BytesIO(image_bytes))
        st.image(image, width=400, caption="Your crop leaf")

    with col2:
        st.markdown("**📊 Image Info**")
        st.info(f"""
        📁 File: {uploaded_file.name}  
        📐 Size: {image.size[0]} x {image.size[1]} px  
        🗂️ Format: {image.format or uploaded_file.type}  
        🌐 Language: {language}  
        🔊 Audio: {'On' if enable_audio else 'Off'}
        """)

    st.markdown("---")
    if st.button("🔍 Analyze Crop Disease", type="primary", use_container_width=True):

        with st.spinner("🤖 AI is analyzing your crop... Please wait..."):

            result = detect_crop_disease(image_bytes)

            translated_diagnosis, translated_recommendation = translate_full_report(
                result['diagnosis'],
                result['recommendation'],
                language
            )

            st.markdown("## 🔬 Analysis Results")

            if result['status'] == 'healthy':
                st.markdown(f"""
                <div class="healthy-box">
                    <h3>✅ {result['diagnosis']}</h3>
                    <p><strong>Confidence:</strong> {result['confidence']}%</p>
                </div>
                """, unsafe_allow_html=True)
            elif result['status'] == 'diseased':
                st.markdown(f"""
                <div class="disease-alert">
                    <h3>⚠️ {result['diagnosis']}</h3>
                    <p><strong>Confidence:</strong> {result['confidence']}%</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.warning(f"⚠️ {result['diagnosis']}")

            if result['all_labels']:
                st.markdown("**🏷️ Labels detected by AI:**")
                st.write(" • ".join(result['all_labels']))

            if result.get('color_info'):
                st.markdown("**🎨 Dominant colors detected:**")
                st.write(" • ".join(result['color_info']))

            st.markdown(f"""
            <div class="result-box">
                <h4>💊 Recommendation (English)</h4>
                <p>{result['recommendation']}</p>
            </div>
            """, unsafe_allow_html=True)

            if language != 'English':
                st.markdown(f"""
                <div class="result-box">
                    <h4>🌐 Diagnosis in {language}</h4>
                    <p style="font-size:18px;">{translated_diagnosis}</p>
                    <hr>
                    <h4>💡 Recommendation in {language}</h4>
                    <p style="font-size:16px;">{translated_recommendation}</p>
                </div>
                """, unsafe_allow_html=True)

            if enable_audio:
                st.markdown("### 🔊 Voice Diagnosis")
                audio_text = f"{translated_diagnosis}. {translated_recommendation}"

                with st.spinner("🎙️ Generating audio..."):
                    audio_bytes = text_to_speech(audio_text, language)

                if audio_bytes:
                    st.audio(audio_bytes, format='audio/mp3')
                    st.success("✅ Audio ready — press play above!")
                else:
                    st.warning("Audio generation failed. Text result is available above.")

            st.markdown("---")
            st.success("✅ Analysis complete! Share results with your nearest Krishi Kendra.")

else:
    st.markdown("""
    <div class="result-box" style="text-align:center; padding:40px;">
        <h2>👆 Upload a leaf photo to begin</h2>
        <p style="font-size:16px; color:#666;">
            Take a clear photo of the affected crop leaf.<br>
            KisanAI will detect the disease and explain it in your language.
        </p>
        <p style="font-size:40px;">🌾🔍🤖</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="result-box" style="text-align:center;">
            <h3>📸</h3>
            <strong>Photo Diagnosis</strong><br>
            <small>Upload any leaf photo for instant AI analysis</small>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="result-box" style="text-align:center;">
            <h3>🌐</h3>
            <strong>6 Indian Languages</strong><br>
            <small>Hindi, Tamil, Telugu, Kannada, Bengali, Marathi</small>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="result-box" style="text-align:center;">
            <h3>🔊</h3>
            <strong>Voice Output</strong><br>
            <small>Hear the diagnosis read aloud in your language</small>
        </div>
        """, unsafe_allow_html=True)