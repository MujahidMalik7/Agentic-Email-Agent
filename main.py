from classifier import classify_email
from drafter import draft_response
from rag import rag_work, search_index
    

def extract_email(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            email_content = f.read()
            return email_content
    except Exception as e:
        print(f"Error reading file: {e}")
        return None
    

email_content = extract_email('emails/email5.txt')
analysis = classify_email(email_content)
response = None 

if analysis.is_lead == True:
    index, chunks = rag_work()
    context = search_index(index, email_content, chunks)
    response = draft_response(email_content, analysis, context)

elif analysis.category == 'spam':
    response = "Spam email detected. No response drafted."

else:
    response = draft_response(email_content, analysis)

print(response)
print ('\n' * 3)

    
