import subprocess
import os
from google import genai

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def getDiff():
    diff = subprocess.check_output(["git", "diff"],text=True)
    return diff 

def main():
    diff = getDiff()
    prompt = f"Review the following code and provide feedback: \n\n Mandatory: provide the output in html that can use send in emails: \n\n{diff}"
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )
    print("Code review feedback")
    print(response.text)

main()