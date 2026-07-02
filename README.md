# KisanAI — Crop Disease Detector for Indian Farmers

A Streamlit web app that lets a farmer photograph a crop leaf and receive
an AI-generated disease diagnosis, translated into their preferred Indian
language, with an optional spoken audio explanation.

## How It Works

1. The farmer uploads a photo of an affected crop leaf.
2. The image is analyzed using AWS Rekognition (object/label detection)
   combined with pixel-level color analysis to identify disease signals
   such as blight, rust, mildew, or leaf spot.
3. The diagnosis and recommended action are translated into the selected
   language using Google Translate.
4. If enabled, the translated result is converted to speech and played
   back to the user.

## Tech Stack

- Python
- Streamlit (frontend/UI)
- AWS Rekognition via boto3 (image analysis)
- Pillow / NumPy (pixel-level color analysis)
- deep-translator (Google Translate integration)
- gTTS (text-to-speech)

## Supported Languages

Hindi, Tamil, Telugu, Kannada, Bengali, Marathi, English

## Supported Crops

Rice, Wheat, Tomato, Potato, Maize, Cotton, Sugarcane

## Project Structure

```
KisanAI/
├── app.py                 Main Streamlit application
├── disease_detector.py    AWS Rekognition + pixel color disease detection
├── translator.py          Google Translate integration
├── tts_engine.py          Text-to-speech generation
├── requirements.txt       Python dependencies
├── .env.example            Example environment configuration
├── .gitignore
├── LICENSE
└── README.md
```

## Setup

1. Clone the repository:
   ```
   git clone https://github.com/<your-username>/KisanAI.git
   cd KisanAI
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Configure AWS credentials. Copy `.env.example` to `.env` and fill in
   your own AWS access key, secret key, and region:
   ```
   AWS_ACCESS_KEY_ID=your-aws-access-key-id
   AWS_SECRET_ACCESS_KEY=your-aws-secret-access-key
   AWS_REGION=ap-south-1
   ```
   The AWS credentials used must belong to an IAM user with permission
   to call Amazon Rekognition's `DetectLabels` action.

4. Run the app:
   ```
   streamlit run app.py
   ```

## Notes

- AWS credentials are never hardcoded in source. They are loaded from
  environment variables at runtime via `python-dotenv`.
- Disease detection combines AWS Rekognition's general label detection
  with a custom pixel-color heuristic layer to catch symptoms (browning,
  yellowing, rust-colored patches, powdery mildew) that generic label
  detection alone may miss.
- Translation and text-to-speech both depend on outbound internet access
  to Google's services at runtime.

## License

This project is licensed under the MIT License. See `LICENSE` for details.
