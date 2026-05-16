from flask import Flask, render_template, request, jsonify
from google.cloud import dialogflow_v2 as dialogflow
import os
import uuid
import tempfile

app = Flask(__name__)

# Connect credentials file
import tempfile

credentials_json = os.getenv("GOOGLE_APPLICATION_CREDENTIALS_JSON")

with tempfile.NamedTemporaryFile(mode="w", delete=False) as temp_file:
    temp_file.write(credentials_json)
    temp_path = temp_file.name

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = temp_path

# Project ID
PROJECT_ID = "askmq-496214"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():

    user_message = request.json['message']

    session_id = str(uuid.uuid4())

    session_client = dialogflow.SessionsClient()

    session = session_client.session_path(
        PROJECT_ID,
        session_id
    )

    text_input = dialogflow.TextInput(
        text=user_message,
        language_code='en'
    )

    query_input = dialogflow.QueryInput(
        text=text_input
    )

    response = session_client.detect_intent(
        request={
            "session": session,
            "query_input": query_input
        }
    )

    bot_reply = response.query_result.fulfillment_text

    return jsonify({
        "reply": bot_reply
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)