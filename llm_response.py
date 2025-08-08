import google.generativeai as genai

genai.configure(api_key="AIzaSyCK8IyrEfhr2ui3Snw9Mhuh0r0BLGq0hwU")

model = genai.GenerativeModel(model_name="gemini")

def generate_response(message):
    try:
        response = model.generate_content(message)
        return response.text
    except:
        return "I'm here for you! Tell me more"
