from groq import Groq
from pydantic import BaseModel, Field
from typing import Literal, Optional
from dotenv import load_dotenv
from groq import Groq
import json
import os 

load_dotenv()
GROQ_API_KEY = os.getenv('GROQ_API_KEY')
client = Groq(api_key = GROQ_API_KEY)


class EmailAnalysis(BaseModel):
    sender_name: str = Field (default=None, description="The name of the email sender")
    summary : str = Field (default=None, description="A brief summary of the email content")
    priority : Literal['high', 'medium', 'low']
    category : Literal['sales', 'support', 'spam', 'billing']
    is_urgent : bool = Field (default=False, description="Indicates if the email is urgent")
    is_lead : bool = Field (default=False, description="Indicates if the email is a potential sales lead")
    key_requests: Optional[str] = Field(default=None, description="Key requests or action items mentioned in the email as a single string, not a list")

def display_analysis(analysis: EmailAnalysis):
    print ('\n' * 3)

    print("--- Email Analysis ---\n")
    print(f"Sender Name: {analysis.sender_name}")
    print(f"Summary: {analysis.summary}")
    print(f"Priority: {analysis.priority}")
    print(f"Category: {analysis.category}")
    print(f"Is Urgent: {analysis.is_urgent}")
    print(f"Is Potential Sales Lead: {analysis.is_lead}")
    if analysis.key_requests:
        print(f"Key Requests/Action Items: {analysis.key_requests}")
    
    print ()
    print ("--- End of Analysis ---")
    print ('\n' * 3)

def classify_email(email_content: str) -> EmailAnalysis:
    response = client.chat.completions.create(
        model = 'llama-3.3-70b-versatile',
        messages = [
            {
                'role': 'system',
                'content': 'Respond only with JSON format. '
                'You are a helpful assistant that summarizes email content and classifies it based on priority, category, urgency, and potential sales lead status.' + json.dumps(EmailAnalysis.model_json_schema())
            },
            {
                'role': 'user',
                'content': email_content
            }
        ],
        max_tokens = 500,
    )   
    raw = response.choices[0].message.content
    raw = raw.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    analysis = EmailAnalysis.model_validate_json(raw)
    display_analysis(analysis)
    return analysis
    