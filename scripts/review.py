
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
    msg["Subject"] = "Code Review Feedback"
    msg["From"] = "sanskargadhe10@gmail.com"
    msg["To"] = "gadhesanskar50@gmail.com"

    msg.set_content("Please find the code review feedback below")
    msg.add_alternative(html_content, subtype="html")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login("sanskargadhe10@gmail.com",
                   os.getenv("MAIL_APP_PASSWORD"))
        smtp.send_message(msg)

    return "Email sent successfully"


def main():
    diff = getDiff()

    if not diff.strip():
        print("No Python code changes detected.")
        return

    prompt = f"""
    You are an experienced Python developer and strict code reviewer.

    Your task is to identify bugs in the changed Python code.

    IMPORTANT REVIEW RULES:

    1. Examine EVERY changed Python file.
    2. Check every function for logical errors.
    3. Compare function names with their actual implementation.
    4. Verify whether mathematical operators are used correctly.
    5. Identify incorrect calculations and unexpected outputs.
    6. Check for division-by-zero errors and runtime errors.
    7. Do not assume code is correct just because it runs.
    8. Do not ignore simple logical mistakes.
    9. Mention the exact file name and function containing each bug.
    10. Explain why the code is incorrect and provide corrected code.

    Example:
    If multiply() uses // instead of *, report the logical error.

    If no bugs are found, explicitly mention that.

    Return a detailed code review in valid HTML format.
    Use headings, bullet points and tables.

    Review the following Git changes:

    {diff}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    html = response.text
    send_email(html)

    print("Code review completed and email sent.")


if __name__ == "__main__":
    main()
