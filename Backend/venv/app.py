# app.py
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
# Import find_dotenv to locate the .env file in a parent directory.
from dotenv import load_dotenv, find_dotenv
import google.generativeai as genai

# Load environment variables, now explicitly looking for the .env file.
# find_dotenv() will search for the file in the current and parent directories.
load_dotenv(find_dotenv())

# Get API keys from environment variables
gemini_api_key = os.getenv("GEMINI_API_KEY")

# Ensure the API key is available
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY not found. Please set it in your .env file.")

# Configure the Gemini API client
genai.configure(api_key=gemini_api_key)

# Initialize the Flask app and CORS
app = Flask(__name__)
CORS(app) 

# Get the Gemini model for content generation
# We will use 'gemini-1.5-flash' for its speed and cost-effectiveness
try:
    model = genai.GenerativeModel('gemini-1.5-flash')
except Exception as e:
    raise RuntimeError(f"Failed to initialize Gemini model: {e}")

@app.route('/api/check', methods=['POST'])
def check_credibility():
    """
    Analyzes the credibility of a given text using the Gemini API.
    """
    data = request.json
    text_to_check = data.get('text', '')

    if not text_to_check:
        return jsonify({"error": "No text provided"}), 400

    print(f"Received text to check: {text_to_check}")

    # Use a well-defined prompt to get a structured and useful response from the AI.
    # We will use the 'gemini-1.5-flash' model to analyze the text.
    prompt = (
        "Analyze the following text for potential misinformation, factual inaccuracies, "
        "or bias. Provide a concise summary of your findings and a brief explanation of "
        "your reasoning. Format your response as a simple paragraph. The analysis should "
        "be neutral and based on a critical evaluation of the provided text, not on "
        "external knowledge. Respond only with the analysis, no extra conversation."
        f"\n\nTEXT: {text_to_check}"
    )

    try:
        # Call the Gemini API to analyze the text.
        # We use a simple generation call for this prototype.
        response = model.generate_content(prompt)
        
        # Extract the text from the response object.
        analysis_text = response.text

        response_data = {
            "analysisSummary": analysis_text
        }
        return jsonify(response_data)
        
    except Exception as e:
        print(f"Error calling Gemini API: {e}")
        return jsonify({"error": "Failed to analyze text with AI."}), 500

if __name__ == '__main__':
    # Running the Flask app on port 5000 in debug mode.
    # Debug mode is useful for development as it auto-reloads the server on code changes.
    app.run(debug=True, port=5000)



















































# import os
# from flask import Flask, request, jsonify
# from flask_cors import CORS
# from dotenv import load_dotenv


# load_dotenv()
# gemini_api_key = os.getenv("GEMINI_API_KEY")
# factcheck_api_key = os.getenv("GOOGLE_FACTCHECK_API_KEY")

# app = Flask(__name__)
# CORS(app) 

# @app.route('/api/check', methods=['POST'])
# def check_credibility():
#     data = request.json
#     text_to_check = data.get('text', '')

#     if not text_to_check:
#         return jsonify({"error": "No text provided"}), 400

#     # Implement API calls here
#     # 1. Call Google Fact Check Tools API with `text_to_check`

#     # 2. Call Gemini API with a prompt to analyze `text_to_check` and explain the reasoning
#     response = client.models.generate_content(
#         model="gemma-3-27b-it",
#         contents=f"Analyze this text for misinformation and bias. Explain your findings in a simple summary. TEXT: {text_to_check}"
#     )

#     # For the prototype, we'll return a simple dummy response
#     # You will replace this with real API logic.
#     response_data = {
#         "factCheckSummary": "This claim has been checked by multiple sources and found to be misleading.",
#         "explainableInsights": "The AI identified a lack of verifiable sources and a highly emotional tone in the original text, which are common indicators of misinformation. Specifically, the claim about 'miracle cures' is not supported by scientific consensus."
#     }

#     return jsonify(response_data)

# if __name__ == '__main__':
#     app.run(debug=True, port=5000)







