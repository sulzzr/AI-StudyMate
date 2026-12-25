
import ollama
import json

response = ollama.chat(
    model="qwen3.5:4b",
    messages=[
        {
            "role": "user",
            "content": """
Create exactly 2 multiple-choice questions about Artificial Intelligence.

Return ONLY valid JSON.
Do not write anything before or after the JSON.

Use this structure:
{
  "questions": [
    {
      "question": "Question",
      "options": ["A", "B", "C", "D"],
      "answer": 0,
      "explanation": "Explanation"
    }
  ]
}
"""
        }
    ],
    options={
        "temperature": 0.2,
        "num_predict": 4000
    }
)

content = response["message"]["content"]

print("FULL RESPONSE:")
print(response)

print("MESSAGE:")
print(response["message"])

print("CONTENT:")
print(repr(response["message"]["content"]))

print("DONE REASON:")
print(response.get("done_reason"))

print("TOTAL TOKENS:")
print(response.get("eval_count"))

if content.strip():
    data = json.loads(content)
    print("JSON VALID:", len(data["questions"]))


