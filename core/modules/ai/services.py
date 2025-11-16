import requests
import json
import re
import logging
from django.conf import settings

def get_ai_api_request():
    """
    Utility to get AI API url and headers for requests.
    Returns:
        url (str): API endpoint
        headers (dict): Auth and content headers
    """
    url = f"{settings.AI_BASE_URL}/chat/completions"
    headers = {
        "Authorization": f"Bearer {settings.AI_API_KEY}",
        "Content-Type": "application/json",
    }
    return url, headers

# Create a logger for this module
logger = logging.getLogger(__name__)

def extract_json(content):
    content = re.sub(r"^```.*?(\n)?", "", content, flags=re.MULTILINE)
    content = re.sub(r"```$", "", content, flags=re.MULTILINE)
    match = re.search(r"\[.*\]", content, re.DOTALL)
    if match:
        return match.group(0)
    match = re.search(r"\{.*\}", content, re.DOTALL)
    if match:
        return match.group(0)
    return "[]"

# --- Example usage for template repo (not F&B specific) ---
def example_ai_api_call():
    """
    Example: Analyze a random product review using AI API utilities.
    """
    text = "The laptop is lightweight and fast, but the battery life is disappointing."
    language = "en"
    url, headers = get_ai_api_request()
    prompt = (
        "You are a strict API for extracting structured product review feedback. "
        "Return ONLY valid compact JSON array, never any explanations, markdown, or text outside the JSON. "
        "Each item: sentiment (positive, neutral, negative), category (e.g. performance, battery, design), "
        "subcategory (optional), issue (optional short phrase for any problem). "
        "Example output: [{\"sentiment\": \"negative\", \"category\": \"battery\", \"issue\": \"short battery life\"}] "
        "If unsure about a field, leave it out."
    )
    payload = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": prompt},
            {"role": "user", "content": text},
        ],
        "temperature": 0,
    }
    try:
        import requests, json
        response = requests.post(url, json=payload, headers=headers, timeout=20)
        response.raise_for_status()
        content = response.json()["choices"][0]["message"]["content"].strip()
        print("Raw AI content:", content)
        json_content = extract_json(content)
        print("Extracted JSON:", json_content)
        result = json.loads(json_content)
        print("Parsed result:", result)
    except Exception as e:
        print("AI error:", e)
        result = []
    return result

# Uncomment to run the example
# example_ai_api_call()
# --- End example ---
