# 🌱 PlantCare AI

### AI-Powered Plant Disease Visual Assessment and Agricultural Education

PlantCare AI is an experimental AI-powered agricultural assistant designed to help farmers examine plant images and access understandable agricultural guidance.

The application uses Google's Gemini Vision capabilities to analyse uploaded images, identify supported crops, describe visible symptoms and provide educational information in the user's preferred language.

## Problem Statement

Plant diseases can reduce agricultural productivity and affect farmers' livelihoods. However, access to timely, understandable agricultural information is not always readily available.

PlantCare AI explores how artificial intelligence and multimodal AI can make agricultural information more accessible to farmers.

## Supported Crops

The current application supports:

- Cassava
- Tomato
- Maize

Users do not need to select a crop manually. The application attempts to identify the crop from the uploaded image.

## Features

- Image upload for plant assessment.
- Automatic identification attempts for supported crops.
- Visual examination of possible disease symptoms.
- Rejection of unsupported images and crops.
- Multilingual agricultural explanations in:
  - English
  - Hausa
  - Yoruba
- Educational information about possible diseases, symptoms, causes, spread and prevention.
- General agricultural management recommendations.

## Language Support

PlantCare AI provides agricultural explanations in three languages:

- **English:** For English-speaking users.
- **Hausa:** To improve accessibility for Hausa-speaking farmers.
- **Yoruba:** To improve accessibility for Yoruba-speaking farmers.

Users can select their preferred language before analysing an image. The AI attempts to provide the entire explanation in the selected language.

## Technology Stack

- Python
- Streamlit
- Google Gemini API
- Gemini 4 Hydrogen
- Python-dotenv

## How It Works

1. A user uploads a plant image.
2. PlantCare AI sends the image for analysis using Gemini Vision.
3. The AI examines whether the image contains a recognisable plant leaf.
4. It attempts to identify whether the crop is cassava, tomato or maize.
5. If the image is supported, it describes visible symptoms and possible conditions.
6. It generates educational agricultural guidance in the selected language.

Unsupported images and crops are rejected rather than being treated as valid plant disease cases.


### Evaluation Notes

The results varied considerably across disease classes. Further training, evaluation and validation are required.

**Important:** The experimental MobileNetV2 classifier is not integrated into the current Streamlit application. The current application uses Gemini Vision directly for image assessment.

## Current Application Status

The Streamlit application supports image uploads, automatic crop identification attempts, visual assessment and multilingual educational explanations.

The application has been tested with:

- Cassava leaf images.
- Tomato plant images, including wide-angle photographs.
- Maize field images.
- Unsupported images, including an office chair.
- Yoruba-language explanations.

These are functional demonstrations, not a comprehensive scientific evaluation.

## Limitations

- Gemini-generated assessments are not confirmed plant disease diagnoses.
- Image quality and lighting can affect the assessment.
- Wide-angle field photographs may not provide sufficient detail for examining individual leaf symptoms.
- Multilingual explanations may require further translation review, especially for local agricultural terminology.
- The MobileNetV2 experiment has not been integrated into the application.
- Real-world agricultural validation is still required.

Users should consult qualified agricultural extension officers when disease identification is uncertain.

## Future Improvements

- Improve disease identification across supported crops.
- Evaluate performance using independently verified images.
- Improve Hausa and Yoruba translation quality.
- Expand locally relevant agricultural recommendations.
- Improve image-quality assessment and unsupported-image rejection.

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd PlantCare_AI
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project directory using `.env.example` as a template:

```text
GEMINI_API_KEY=your_gemini_api_key_here
```

Run the application:

```bash
streamlit run app.py
```

## Disclaimer

PlantCare AI is an experimental agricultural education project. Its AI-generated assessments are not confirmed plant disease diagnoses and should not replace professional agricultural advice.