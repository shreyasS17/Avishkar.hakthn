from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required


# ==========================================================
# AI BLUEPRINT
# ==========================================================

ai_bp = Blueprint(
    "ai",
    __name__,
    url_prefix="/api/ai"
)


# ==========================================================
# SUPPORTED LANGUAGES
# ==========================================================

SUPPORTED_LANGUAGES = {

    "english": "English",
    "hindi": "Hindi",
    "kannada": "Kannada",
    "telugu": "Telugu",
    "tamil": "Tamil",
    "malayalam": "Malayalam",
    "marathi": "Marathi",
    "bengali": "Bengali",
    "gujarati": "Gujarati",
    "punjabi": "Punjabi",
    "urdu": "Urdu",
    "odia": "Odia",
    "assamese": "Assamese",
    "nepali": "Nepali",
    "sanskrit": "Sanskrit",
    "konkani": "Konkani",
    "maithili": "Maithili",
    "dogri": "Dogri",
    "kashmiri": "Kashmiri",
    "manipuri": "Manipuri",
    "bodo": "Bodo",
    "sindhi": "Sindhi",
    "santali": "Santali",
    "arabic": "Arabic",
    "french": "French",
    "spanish": "Spanish",
    "german": "German",
    "chinese": "Chinese",
    "japanese": "Japanese"
}


# ==========================================================
# BASIC AGRICULTURE KNOWLEDGE
# ==========================================================

KNOWLEDGE = {

    "tomato": {

        "yellow leaves": {
            "answer": (
                "Tomato leaves turning yellow may be caused by "
                "overwatering, nutrient deficiency, poor drainage, "
                "or disease."
            ),

            "steps": [
                "Check whether the soil is too wet.",
                "Improve drainage if water is accumulating.",
                "Avoid excessive watering.",
                "Check for nitrogen deficiency.",
                "Inspect the underside of leaves for pests."
            ]
        },

        "leaf curl": {
            "answer": (
                "Tomato leaf curl can be caused by viral infection, "
                "whiteflies, heat stress, or water stress."
            ),

            "steps": [
                "Check the plant for whiteflies.",
                "Remove severely affected leaves.",
                "Control insect pests.",
                "Avoid excessive fertilizer.",
                "Maintain regular watering."
            ]
        },

        "brown spots": {
            "answer": (
                "Brown spots on tomato leaves may indicate fungal "
                "infection such as early blight."
            ),

            "steps": [
                "Remove severely infected leaves.",
                "Avoid watering directly on the leaves.",
                "Improve air circulation.",
                "Remove infected plant material.",
                "Consider an appropriate fungicide if the infection spreads."
            ]
        }
    },


    "rice": {

        "yellow leaves": {
            "answer": (
                "Yellow rice leaves can be caused by nitrogen deficiency, "
                "water management problems, or nutrient imbalance."
            ),

            "steps": [
                "Check soil moisture.",
                "Inspect the crop for pests.",
                "Check for nutrient deficiency.",
                "Maintain proper water management.",
                "Apply fertilizer based on soil requirements."
            ]
        },

        "brown spots": {
            "answer": (
                "Brown spots on rice leaves may be related to fungal "
                "or bacterial diseases."
            ),

            "steps": [
                "Inspect affected plants carefully.",
                "Avoid excessive nitrogen fertilizer.",
                "Maintain proper field drainage.",
                "Remove severely affected plants when appropriate.",
                "Consult an agricultural expert if the disease spreads."
            ]
        }
    },


    "wheat": {

        "yellow leaves": {
            "answer": (
                "Yellowing wheat leaves may result from nutrient deficiency, "
                "water stress, or disease."
            ),

            "steps": [
                "Check soil moisture.",
                "Inspect the crop for insects.",
                "Check nitrogen availability.",
                "Maintain proper irrigation.",
                "Look for signs of fungal disease."
            ]
        }
    },


    "maize": {

        "yellow leaves": {
            "answer": (
                "Yellow maize leaves may indicate nitrogen deficiency, "
                "water stress, or root problems."
            ),

            "steps": [
                "Check soil moisture.",
                "Inspect the roots and soil.",
                "Check nitrogen availability.",
                "Avoid waterlogging.",
                "Apply nutrients according to soil requirements."
            ]
        }
    },


    "potato": {

        "yellow leaves": {
            "answer": (
                "Yellow potato leaves may be caused by nutrient deficiency, "
                "water stress, or disease."
            ),

            "steps": [
                "Check soil drainage.",
                "Inspect the leaves for disease symptoms.",
                "Check for insect infestation.",
                "Avoid overwatering.",
                "Use appropriate crop protection if necessary."
            ]
        }
    }
}


# ==========================================================
# TRANSLATIONS
# ==========================================================

TRANSLATIONS = {

    "english": {
        "yellow leaves": "Yellow leaves may be caused by overwatering, nutrient deficiency, poor drainage, or disease.",
        "leaf curl": "Leaf curl may be caused by viral infection, insects, heat stress, or water stress.",
        "brown spots": "Brown spots may indicate a fungal or bacterial disease.",
        "general": "Please provide the crop name and describe the problem you are seeing."
    },


    "kannada": {
        "yellow leaves": "ಹಳದಿ ಎಲೆಗಳು ಹೆಚ್ಚು ನೀರು, ಪೋಷಕಾಂಶಗಳ ಕೊರತೆ, ಸರಿಯಾದ ನೀರು ಹರಿಯದಿರುವುದು ಅಥವಾ ರೋಗದಿಂದ ಉಂಟಾಗಬಹುದು.",
        "leaf curl": "ಎಲೆಗಳು ಸುರುಳಿಯಾಗುವುದು ವೈರಸ್, ಕೀಟಗಳು, ಹೆಚ್ಚಿನ ಉಷ್ಣತೆ ಅಥವಾ ನೀರಿನ ಒತ್ತಡದಿಂದ ಉಂಟಾಗಬಹುದು.",
        "brown spots": "ಎಲೆಗಳ ಮೇಲಿನ ಕಂದು ಕಲೆಗಳು ಶಿಲೀಂಧ್ರ ಅಥವಾ ಬ್ಯಾಕ್ಟೀರಿಯಾ ರೋಗದ ಲಕ್ಷಣವಾಗಿರಬಹುದು.",
        "general": "ದಯವಿಟ್ಟು ಬೆಳೆಯ ಹೆಸರನ್ನು ಮತ್ತು ನೀವು ಗಮನಿಸುತ್ತಿರುವ ಸಮಸ್ಯೆಯನ್ನು ತಿಳಿಸಿ."
    },


    "hindi": {
        "yellow leaves": "पीली पत्तियां अधिक पानी, पोषक तत्वों की कमी, खराब जल निकासी या बीमारी के कारण हो सकती हैं।",
        "leaf curl": "पत्तियों का मुड़ना वायरस, कीड़ों, अधिक गर्मी या पानी की समस्या के कारण हो सकता है।",
        "brown spots": "पत्तियों पर भूरे धब्बे फंगल या बैक्टीरियल बीमारी का संकेत हो सकते हैं।",
        "general": "कृपया फसल का नाम और दिखाई दे रही समस्या बताएं।"
    },


    "telugu": {
        "yellow leaves": "పసుపు ఆకులు అధిక నీరు, పోషక లోపం, నీటి పారుదల సమస్య లేదా వ్యాధి వల్ల రావచ్చు.",
        "leaf curl": "ఆకులు ముడుచుకోవడం వైరస్, పురుగులు, అధిక వేడి లేదా నీటి ఒత్తిడి వల్ల రావచ్చు.",
        "brown spots": "ఆకులపై గోధుమ రంగు మచ్చలు ఫంగస్ లేదా బ్యాక్టీరియా వ్యాధికి సంకేతం కావచ్చు.",
        "general": "దయచేసి పంట పేరు మరియు మీరు గమనిస్తున్న సమస్యను వివరించండి."
    },


    "tamil": {
        "yellow leaves": "மஞ்சள் இலைகள் அதிக நீர், ஊட்டச்சத்து குறைபாடு, மோசமான வடிகால் அல்லது நோயால் ஏற்படலாம்.",
        "leaf curl": "இலை சுருட்டல் வைரஸ், பூச்சிகள், அதிக வெப்பம் அல்லது நீர் அழுத்தத்தால் ஏற்படலாம்.",
        "brown spots": "இலைகளில் பழுப்பு நிற புள்ளிகள் பூஞ்சை அல்லது பாக்டீரியா நோயைக் குறிக்கலாம்.",
        "general": "பயிரின் பெயரையும் நீங்கள் காணும் பிரச்சனையையும் தெரிவிக்கவும்."
    },


    "malayalam": {
        "yellow leaves": "മഞ്ഞ ഇലകൾ അമിതമായ വെള്ളം, പോഷകക്കുറവ്, മോശം ഡ്രെയിനേജ് അല്ലെങ്കിൽ രോഗം മൂലം ഉണ്ടാകാം.",
        "leaf curl": "ഇല ചുരുളുന്നത് വൈറസ്, കീടങ്ങൾ, അമിത ചൂട് അല്ലെങ്കിൽ ജല സമ്മർദ്ദം മൂലം ഉണ്ടാകാം.",
        "brown spots": "ഇലകളിലെ തവിട്ട് പാടുകൾ ഫംഗസ് അല്ലെങ്കിൽ ബാക്ടീരിയ രോഗത്തിന്റെ ലക്ഷണമാകാം.",
        "general": "വിളയുടെ പേരും നിങ്ങൾ കാണുന്ന പ്രശ്നവും വ്യക്തമാക്കുക."
    },


    "marathi": {
        "yellow leaves": "पिवळी पाने जास्त पाणी, पोषक तत्वांची कमतरता, खराब निचरा किंवा रोगामुळे होऊ शकतात.",
        "leaf curl": "पानांचे वळणे विषाणू, कीटक, जास्त उष्णता किंवा पाण्याच्या ताणामुळे होऊ शकते.",
        "brown spots": "पानांवरील तपकिरी डाग बुरशी किंवा जिवाणूजन्य रोगाचे लक्षण असू शकतात.",
        "general": "कृपया पिकाचे नाव आणि दिसणारी समस्या सांगा."
    },


    "bengali": {
        "yellow leaves": "হলুদ পাতা অতিরিক্ত জল, পুষ্টির অভাব, খারাপ নিষ্কাশন বা রোগের কারণে হতে পারে।",
        "leaf curl": "পাতা কুঁকড়ে যাওয়া ভাইরাস, পোকামাকড়, অতিরিক্ত গরম বা জলের চাপের কারণে হতে পারে।",
        "brown spots": "পাতায় বাদামী দাগ ছত্রাক বা ব্যাকটেরিয়াজনিত রোগের লক্ষণ হতে পারে।",
        "general": "ফসলের নাম এবং আপনি যে সমস্যাটি দেখছেন তা জানান।"
    },


    "gujarati": {
        "yellow leaves": "પીળા પાંદડા વધુ પાણી, પોષક તત્વોની અછત, ખરાબ ડ્રેનેજ અથવા રોગને કારણે થઈ શકે છે.",
        "leaf curl": "પાંદડા વળવા વાયરસ, જીવાતો, વધુ ગરમી અથવા પાણીના તણાવને કારણે થઈ શકે છે.",
        "brown spots": "પાંદડા પરના ભૂરા ડાઘ ફૂગ અથવા બેક્ટેરિયલ રોગના સંકેત હોઈ શકે છે.",
        "general": "કૃપા કરીને પાકનું નામ અને દેખાતી સમસ્યા જણાવો."
    },


    "punjabi": {
        "yellow leaves": "ਪੀਲੇ ਪੱਤੇ ਜ਼ਿਆਦਾ ਪਾਣੀ, ਪੋਸ਼ਕ ਤੱਤਾਂ ਦੀ ਘਾਟ, ਖਰਾਬ ਨਿਕਾਸ ਜਾਂ ਬਿਮਾਰੀ ਕਾਰਨ ਹੋ ਸਕਦੇ ਹਨ।",
        "leaf curl": "ਪੱਤਿਆਂ ਦਾ ਮੁੜਨਾ ਵਾਇਰਸ, ਕੀੜਿਆਂ, ਜ਼ਿਆਦਾ ਗਰਮੀ ਜਾਂ ਪਾਣੀ ਦੇ ਤਣਾਅ ਕਾਰਨ ਹੋ ਸਕਦਾ ਹੈ।",
        "brown spots": "ਪੱਤਿਆਂ ਉੱਤੇ ਭੂਰੇ ਧੱਬੇ ਫੰਗਸ ਜਾਂ ਬੈਕਟੀਰੀਆ ਦੀ ਬਿਮਾਰੀ ਦਾ ਸੰਕੇਤ ਹੋ ਸਕਦੇ ਹਨ।",
        "general": "ਕਿਰਪਾ ਕਰਕੇ ਫਸਲ ਦਾ ਨਾਮ ਅਤੇ ਸਮੱਸਿਆ ਦੱਸੋ।"
    }
}


# ==========================================================
# DETECT CROP
# ==========================================================

def detect_crop(question):

    question = question.lower()

    crops = [
        "tomato",
        "rice",
        "wheat",
        "maize",
        "potato"
    ]

    for crop in crops:

        if crop in question:
            return crop

    return None


# ==========================================================
# DETECT PROBLEM
# ==========================================================

def detect_problem(question):

    question = question.lower()

    if (
        "yellow" in question
        or "yellowing" in question
        or "yellow leaves" in question
    ):
        return "yellow leaves"

    if (
        "curl" in question
        or "curled" in question
        or "leaf curl" in question
    ):
        return "leaf curl"

    if (
        "brown spot" in question
        or "brown spots" in question
        or "spots" in question
    ):
        return "brown spots"

    return "general"


# ==========================================================
# GENERATE ANSWER
# ==========================================================

def generate_answer(question, language):

    crop = detect_crop(question)
    problem = detect_problem(question)

    # ------------------------------------------------------
    # Check knowledge base
    # ------------------------------------------------------

    if (
        crop
        and crop in KNOWLEDGE
        and problem in KNOWLEDGE[crop]
    ):

        information = KNOWLEDGE[crop][problem]

        english_answer = information["answer"]

        steps = information["steps"]

    else:

        english_answer = (
            "I need more information about the crop and problem "
            "to provide a more specific recommendation."
        )

        steps = [
            "Tell me the crop name.",
            "Describe the symptoms.",
            "Mention how long the problem has been present.",
            "Check the plant for pests or disease symptoms.",
            "Avoid applying chemicals without identifying the problem."
        ]


    # ------------------------------------------------------
    # Translation
    # ------------------------------------------------------

    if language in TRANSLATIONS:

        translation_key = problem

        translated = TRANSLATIONS[language].get(
            translation_key
        )

        if translated:

            return translated, steps, crop, problem


    # ------------------------------------------------------
    # English fallback
    # ------------------------------------------------------

    return english_answer, steps, crop, problem


# ==========================================================
# AI HEALTH
# ==========================================================

@ai_bp.route("/health", methods=["GET"])
def ai_health():

    return jsonify({
        "status": "success",
        "message": "AgriConnect AI Assistant is working",
        "supported_languages": len(SUPPORTED_LANGUAGES)
    }), 200


# ==========================================================
# GET SUPPORTED LANGUAGES
# ==========================================================

@ai_bp.route("/languages", methods=["GET"])
def get_languages():

    return jsonify({
        "status": "success",
        "count": len(SUPPORTED_LANGUAGES),
        "languages": SUPPORTED_LANGUAGES
    }), 200


# ==========================================================
# VOICE LANGUAGES
# ==========================================================

@ai_bp.route("/voice/languages", methods=["GET"])
def voice_languages():

    return jsonify({
        "status": "success",
        "message": "Voice languages available",
        "count": len(SUPPORTED_LANGUAGES),
        "languages": SUPPORTED_LANGUAGES
    }), 200


# ==========================================================
# AI CHAT
# ==========================================================

@ai_bp.route("/chat", methods=["POST"])
@jwt_required()
def ai_chat():

    data = request.get_json()

    if not data:

        return jsonify({
            "status": "error",
            "message": "Request body is required"
        }), 400


    question = data.get("question", "").strip()

    language = data.get(
        "language",
        "english"
    ).lower().strip()


    # ------------------------------------------------------
    # Validate question
    # ------------------------------------------------------

    if not question:

        return jsonify({
            "status": "error",
            "message": "Question is required"
        }), 400


    # ------------------------------------------------------
    # Validate language
    # ------------------------------------------------------

    if language not in SUPPORTED_LANGUAGES:

        return jsonify({
            "status": "error",
            "message": "Unsupported language",
            "supported_languages": SUPPORTED_LANGUAGES
        }), 400


    # ------------------------------------------------------
    # Generate response
    # ------------------------------------------------------

    answer, steps, crop, problem = generate_answer(
        question,
        language
    )


    # ------------------------------------------------------
    # Response
    # ------------------------------------------------------

    return jsonify({

        "status": "success",

        "assistant": {

            "crop": crop,

            "problem": problem,

            "language": language,

            "language_name": SUPPORTED_LANGUAGES[language],

            "answer": answer,

            "recommended_steps": steps
        }

    }), 200