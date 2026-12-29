import subprocess
import os
from google import genai
import smtplib
from email.message import EmailMessage

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))


def getDiff():
    base_sha = os.getenv("BASE_SHA")
    head_sha = os.getenv("HEAD_SHA")

    diff = subprocess.check_output(
        ["git", "diff", base_sha, head_sha, "--", "*.py"],
        text=True
    )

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

    if not diff.strip():
        print("No Python code changes detected.")
        return

    prompt = f"""
    Review the following code changes.

    Provide:
    1. Bugs and logical errors.
    2. Code quality improvements.
    3. Suggestions for optimization.
    4. Security issues, if any.

    Mandatory: Return the feedback in HTML format
    suitable for sending through email.

    Code changes:
    {diff}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    html = response.text
    send_email(html)

main()