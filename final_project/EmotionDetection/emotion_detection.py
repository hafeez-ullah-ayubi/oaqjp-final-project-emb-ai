import json
import requests


def emotion_detector(text_to_analyze):
    """Send text to the Watson NLP Emotion Predict function and format the result.

    Args:
        text_to_analyze (str): The text to be analysed for emotion.

    Returns:
        dict: Scores for anger, disgust, fear, joy and sadness, plus the
        dominant emotion. If the server returns status code 400 (e.g. blank
        input), every value in the dictionary is None.
    """
    url = (
        "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )
    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }
    input_json = {"raw_document": {"text": text_to_analyze}}

    response = requests.post(url, json=input_json, headers=headers, timeout=10)

    # Blank or invalid input: return the same keys with all values set to None
    if response.status_code == 400:
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None,
        }

    # Convert the response text into a dictionary
    formatted_response = json.loads(response.text)

    # Extract the emotion scores
    emotions = formatted_response["emotionPredictions"][0]["emotion"]

    anger_score = emotions["anger"]
    disgust_score = emotions["disgust"]
    fear_score = emotions["fear"]
    joy_score = emotions["joy"]
    sadness_score = emotions["sadness"]

    # Find the dominant emotion (highest score)
    scores = {
        "anger": anger_score,
        "disgust": disgust_score,
        "fear": fear_score,
        "joy": joy_score,
        "sadness": sadness_score,
    }
    dominant_emotion = max(scores, key=scores.get)

    return {
        "anger": anger_score,
        "disgust": disgust_score,
        "fear": fear_score,
        "joy": joy_score,
        "sadness": sadness_score,
        "dominant_emotion": dominant_emotion,
    }