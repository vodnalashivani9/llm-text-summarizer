import os
import sys
import json 
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_input():
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r") as f:
            return f.read()
    else:
        print("Paste your text (Ctrl+D to finish):")
        return sys.stdin.read()

def summarize(text):
    prompt = f"""
    Analyze the following text and return:
    1. One sentence summary
    2. Three key points
    3. Sentiment (positive, neutral, negative)

    Return ONLY JSON:
    {{
        "summary": "",
        "key_points": ["", "", ""],
        "sentiment": ""
    }}

    Text:
    {text}
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    return json.loads(response.choices[0].message.content)

def print_output(result):
    print("\nSUMMARY:")
    print(result["summary"])

    print("\nKEY POINTS:")
    for point in result["key_points"]:
        print(f"- {point}")

    print("\nSENTIMENT:")
    print(result["sentiment"])

def main():
    text = get_input()

    if not text.strip():
        print("Error: Empty input")
        return

    try:
        result = summarize(text)
        print_output(result)
    except Exception as e:
        print("Error:", str(e))

if __name__ == "__main__":
    main()