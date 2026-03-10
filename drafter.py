import os
from groq import Groq
from dotenv import load_dotenv
from classifier import EmailAnalysis

load_dotenv()
Groq_api_key = os.getenv('GROQ_API_KEY')
client = Groq(api_key = Groq_api_key)

def draft_response(email_text : str, classification : EmailAnalysis, context : str = None) -> str:
    context_section = f"\n\n context: {context}" if context else ""
    response = client.chat.completions.create(
        model = 'llama-3.3-70b-versatile',
        messages = [
            {
                'role': 'system',
                'content': 'You are a helpful assistant that drafts email responses based on the content and classification of the incoming email. Use the provided context to inform your response if it is relevant. '+
                """
                Always sign off the email with this exact signature:
                Best regards,
                Muhammad Mujahid Tufail
                Sales Team, TechNova Solutions
                mujahidtufail726@gmail.com
                03020700910
                """
            },
            {
                'role': 'user',
                'content': f'Email content: {email_text}\n\nClassification: {classification.model_dump()} {context_section}'
            }
        ]
    )
    return response.choices[0].message.content