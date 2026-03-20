# LLM Text Summarizer

## 📌 Description
This is a simple command-line tool that takes unstructured text as input and generates a structured summary using an LLM API.

The output includes:
- One sentence summary
- Three key points
- Sentiment (positive / neutral / negative)

---

## ⚙️ Setup Instructions

1. Install dependencies:
pip install groq

2. Set API key:
For PowerShell:
$env:GROQ_API_KEY="your_api_key"

3. Run the tool:
python app.py input.txt

OR

python app.py (paste text manually)

---

## 🤖 API Used
Groq API (LLaMA 3.1 8B Instant)

Reason:
- Free to use
- Fast response
- Easy integration

---

## 🧠 Prompt Design
The prompt is designed to:
- Force structured JSON output
- Ensure consistency
- Make parsing easy in code

---

## ⚖️ Trade-offs
- Basic error handling
- No retry mechanism
- No UI (CLI only)

---

## 🚀 Future Improvements
- Add batch file support
- Add confidence score
- Build web UI

---

## 📊 Example Output

SUMMARY:
Discipline helps individuals stay consistent and achieve long-term success.

KEY POINTS:
- Discipline builds strong habits
- Motivation is temporary
- Consistency leads to success

SENTIMENT:
Positive