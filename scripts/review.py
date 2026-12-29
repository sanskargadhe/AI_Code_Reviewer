import subprocess
import os
from google import genai
import smtplib
from email.message import EmailMessage

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def getDiff():
    diff = subprocess.check_output(["git", "diff"],text=True)
    return diff 

def send_email(html_content):   
    msg = EmailMessage()
    msg["Subject"] = 'Code Review Feedback' 
    msg["From"] = 'sanskargadhe10@gmail.com'
    msg["to"] = 'gadhesanskar50@gmail.com'
    msg.set_content("Please find the code review feedback below")
    msg.add_alternative(html_content, subtype='html')

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login('sanskargadhe10', os.getenv("MAIL_APP_PASSWORD"))
        smtp.send_message(msg)
    return "Email sent successfully"

def main():
    diff = getDiff()
    prompt = f"Review the following code and provide feedback: \n\n Mandatory: provide the output in html that can use send in emails: \n\n{diff}"
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )
    html = response.text
    send_email(html)

main()