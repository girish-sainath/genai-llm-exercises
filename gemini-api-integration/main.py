import google.generativeai as genai

import os

api_key = os.environ.get('GOOGLE_API_KEY')
if not api_key:
    raise ValueError("GOOGLE_API_KEY environment variable not set")

def configure_genai(genai, api_key):
    genai.configure(api_key=api_key)
    return genai

def configure_genai_model(genai):
    model = genai.GenerativeModel(model_name='gemini-1.5-flash')
    return model

def query_genai_model(model, query):
    response = model.generate_content(query)
    return response.text

def main():
    print('Hello from gemini-api-integration!')
    configure_genai(genai, api_key)
    model = configure_genai_model(genai)
    text = query_genai_model(model, 'How do I create agents with Agent Development Kit')
    print('\n\nHere is the response from the LLM Model:\n\n')
    print(text)


if __name__ == '__main__':
    main()
