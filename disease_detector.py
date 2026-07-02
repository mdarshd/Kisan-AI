import boto3
import os
from dotenv import load_dotenv
from PIL import Image
import io
import numpy as np

load_dotenv()

def get_rekognition_client():
    return boto3.client(
        'rekognition',
        aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
        aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
        region_name=os.getenv('AWS_REGION')
    )

def analyze_pixel_colors(image_bytes):
    """
    Directly analyze pixel colors in the image.
    Returns disease signals based on actual pixel data.
    """
    img = Image.open(io.BytesIO(image_bytes)).convert('RGB')
    img = img.resize((150, 150))  # Fast processing
    pixels = np.array(img)

    r = pixels[:,:,0].flatten()
    g = pixels[:,:,1].flatten()
    b = pixels[:,:,2].flatten()

    total = len(r)

    # Count disease-indicating pixels
    # Brown pixels: high R, medium G, low B
    brown_mask = (r > 120) & (g > 60) & (g < 150) & (b < 100) & (r > g) & (r > b)
    brown_pct = np.sum(brown_mask) / total * 100

    # Yellow pixels: high R, high G, low B
    yellow_mask = (r > 150) & (g > 150) & (b < 100)
    yellow_pct = np.sum(yellow_mask) / total * 100

    # Black/dark pixels: all channels low (necrosis)
    dark_mask = (r < 80) & (g < 80) & (b < 80)
    dark_pct = np.sum(dark_mask) / total * 100

    # White/gray patches: all channels high and similar (mildew)
    white_mask = (r > 180) & (g > 180) & (b > 180)
    white_pct = np.sum(white_mask) / total * 100

    # Healthy green pixels: G dominant
    green_mask = (g > r) & (g > b) & (g > 80)
    green_pct = np.sum(green_mask) / total * 100

    # Orange pixels: very high R, medium G, very low B (rust)
    orange_mask = (r > 180) & (g > 80) & (g < 160) & (b < 80)
    orange_pct = np.sum(orange_mask) / total * 100

    return {
        'brown_pct': round(brown_pct, 1),
        'yellow_pct': round(yellow_pct, 1),
        'dark_pct': round(dark_pct, 1),
        'white_pct': round(white_pct, 1),
        'green_pct': round(green_pct, 1),
        'orange_pct': round(orange_pct, 1),
        'non_green_pct': round(100 - green_pct, 1)
    }

def detect_crop_disease(image_bytes):
    client = get_rekognition_client()

    # Get Rekognition labels
    response = client.detect_labels(
        Image={'Bytes': image_bytes},
        MaxLabels=30,
        MinConfidence=50
    )
    labels = response.get('Labels', [])
    all_labels = [label['Name'] for label in labels]
    confidences = {label['Name']: round(label['Confidence'], 1) for label in labels}
    all_labels_lower = [l.lower() for l in all_labels]

    # Get pixel-level color analysis
    colors = analyze_pixel_colors(image_bytes)

    detected_disease = None
    disease_confidence = 0

    # ── Step 1: Direct keyword match in Rekognition labels ──
    disease_keywords = {
        'blight': ('Blight Disease', 88),
        'rust': ('Rust Disease', 88),
        'mildew': ('Powdery Mildew', 88),
        'mold': ('Mold/Fungal Infection', 88),
        'fungus': ('Fungal Infection', 88),
        'rot': ('Root/Stem Rot', 88),
        'mosaic': ('Mosaic Virus', 88),
        'wilt': ('Wilt Disease', 88),
        'spot': ('Leaf Spot Disease', 88),
        'lesion': ('Leaf Lesion', 88),
        'necrosis': ('Necrosis', 88),
        'chlorosis': ('Chlorosis', 88),
        'scab': ('Scab Disease', 88),
        'canker': ('Canker Disease', 88),
        'smut': ('Smut Disease', 88),
    }

    for label_lower in all_labels_lower:
        for keyword, (disease_name, conf) in disease_keywords.items():
            if keyword in label_lower:
                detected_disease = disease_name
                disease_confidence = conf
                break
        if detected_disease:
            break

    # ── Step 2: Pixel color disease detection ───────────────
    if not detected_disease:
        brown = colors['brown_pct']
        yellow = colors['yellow_pct']
        dark = colors['dark_pct']
        white = colors['white_pct']
        green = colors['green_pct']
        orange = colors['orange_pct']

        if orange > 8:
            detected_disease = 'Rust Disease'
            disease_confidence = min(70 + orange * 1.5, 95)
        elif brown > 15 and dark > 5:
            detected_disease = 'Leaf Blight Disease'
            disease_confidence = min(65 + brown * 0.8 + dark * 0.5, 95)
        elif brown > 10 and yellow > 5:
            detected_disease = 'Leaf Spot Disease'
            disease_confidence = min(65 + brown * 0.7 + yellow * 0.5, 95)
        elif brown > 8:
            detected_disease = 'Leaf Spot Disease'
            disease_confidence = min(60 + brown * 1.2, 95)
        elif yellow > 20:
            detected_disease = 'Chlorosis (Yellowing)'
            disease_confidence = min(60 + yellow * 0.8, 95)
        elif white > 15 and green > 10:
            detected_disease = 'Powdery Mildew'
            disease_confidence = min(65 + white * 0.7, 95)
        elif dark > 15:
            detected_disease = 'Fungal Infection / Necrosis'
            disease_confidence = min(62 + dark * 0.9, 95)
        elif brown > 5 and yellow > 5:
            detected_disease = 'Early Stage Disease'
            disease_confidence = min(58 + brown + yellow, 85)

    # ── Step 3: Insect damage check ─────────────────────────
    if not detected_disease:
        insect_labels = ['insect', 'bug', 'pest', 'caterpillar', 'aphid',
                        'mite', 'worm', 'larva', 'beetle', 'fly']
        has_insect = any(any(i in label for i in insect_labels)
                        for label in all_labels_lower)
        if has_insect:
            detected_disease = 'Insect/Pest Damage'
            disease_confidence = 82

    # ── Plant check ──────────────────────────────────────────
    plant_labels = ['leaf', 'plant', 'tree', 'vegetation', 'flower',
                    'herb', 'grass', 'crop', 'agriculture', 'foliage',
                    'botany', 'nature', 'garden', 'farm', 'rice', 'wheat',
                    'tomato', 'potato', 'maize', 'corn', 'cotton']
    is_plant = any(p in l.lower() for l in all_labels for p in plant_labels)

    # ── Build result ─────────────────────────────────────────
    if detected_disease:
        # Final confidence boost from supporting signals
        boost = 0
        if is_plant:
            boost += 8
        if colors['non_green_pct'] > 30:
            boost += 7
        if colors['brown_pct'] > 5:
            boost += 5
        if colors['dark_pct'] > 5:
            boost += 3

        final_confidence = min(round(disease_confidence + boost, 1), 97.0)

        result = {
            'status': 'diseased',
            'diagnosis': f'{detected_disease} detected — visible symptoms on leaf surface.',
            'confidence': final_confidence,
            'all_labels': all_labels[:8],
            'color_info': [
                f"Brown: {colors['brown_pct']}%",
                f"Yellow: {colors['yellow_pct']}%",
                f"Dark: {colors['dark_pct']}%",
                f"Green: {colors['green_pct']}%"
            ],
            'recommendation': get_recommendation(detected_disease)
        }
    elif is_plant:
        result = {
            'status': 'healthy',
            'diagnosis': 'Plant appears Healthy — No major disease detected.',
            'confidence': max(confidences.values()) if confidences else 0,
            'all_labels': all_labels[:8],
            'color_info': [f"Green: {colors['green_pct']}%"],
            'recommendation': 'Continue regular watering and fertilization. Monitor weekly.'
        }
    else:
        result = {
            'status': 'unknown',
            'diagnosis': 'Could not identify a plant in this image.',
            'confidence': 0,
            'all_labels': all_labels[:8],
            'color_info': [],
            'recommendation': 'Please upload a clear close-up photo of the crop leaf.'
        }

    return result


def get_recommendation(disease):
    lower = disease.lower()
    if 'blight' in lower:
        return 'Apply copper-based fungicide. Remove infected leaves. Avoid overhead watering.'
    elif 'rust' in lower:
        return 'Use sulfur-based fungicide. Improve air circulation between plants.'
    elif 'mildew' in lower:
        return 'Apply neem oil spray. Reduce humidity. Ensure proper sunlight.'
    elif 'spot' in lower or 'patch' in lower:
        return 'Remove infected leaves immediately. Apply mancozeb fungicide. Avoid wetting leaves.'
    elif 'wilt' in lower:
        return 'Check drainage. Apply potassium fertilizer. Remove severely wilted plants.'
    elif 'mosaic' in lower:
        return 'No cure for virus. Remove infected plants. Control aphid population.'
    elif 'rot' in lower:
        return 'Improve soil drainage. Reduce watering. Apply systemic fungicide.'
    elif 'fungal' in lower or 'necrosis' in lower:
        return 'Apply broad-spectrum fungicide. Ensure good air circulation.'
    elif 'insect' in lower or 'pest' in lower:
        return 'Apply neem oil or pyrethrin spray. Use yellow sticky traps.'
    elif 'yellow' in lower or 'chlorosis' in lower:
        return 'Apply nitrogen-rich fertilizer. Check soil pH. Ensure proper irrigation.'
    elif 'early' in lower:
        return 'Monitor closely. Apply preventive fungicide. Remove suspicious leaves.'
    else:
        return 'Consult local agricultural extension officer for detailed advice.'