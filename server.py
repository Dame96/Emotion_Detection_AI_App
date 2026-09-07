"""Impoting neccessary modules"""
from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector
# importing NLP function from package 


app = Flask("Emotion Detector")
# instanciating and naming flask app.


@app.route("/")
def render_index_page():
    """ This method will return the home page to the user"""
    return render_template("index.html"), 200 # success status code.


@app.route("/emotionDetector")
def emot_detect():
    """This route will process text sent in the query params."""
    """Accesses each of the values from the response."""

    text_to_analyze = request.args.get("textToAnalyze")

    response = emotion_detector(text_to_analyze)

    anger = response["anger"]
    disgust = response["disgust"]
    fear = response["fear"]
    joy = response["joy"]
    sadness = response["sadness"]
    dominant_emotion = response["dominant_emotion"]

    if dominant_emotion is None:
        return {"message": "Invalid text! Please try again!"}

    return (f"For the given statement, the system response is 'anger': {anger},"
        f"'disgust': {disgust},'fear': {fear},'joy': {joy}, 'sadness': {sadness}."
         f"The dominant emotion is {dominant_emotion}"), 200   

        # formatted repsonse with successful status code.

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    