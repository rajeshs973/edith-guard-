import requests
key = "AQ.Ab8RN6Jm0J-s9NhpgdVm8ApPO5BIgpg2FaoSrTwoxwBGQTeCGg"
model = "gemini-flash-latest"
url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={key}"
payload = {
    "system_instruction": {"parts": [{"text": "system"}]},
    "contents": [{"role": "user", "parts": [{"text": "hello"}]}],
    "generationConfig": {"temperature": 0.3, "maxOutputTokens": 2048}
}
try:
    response = requests.post(url, json=payload, headers={"Content-Type": "application/json"})
    print("STATUS:", response.status_code)
    print("BODY:", response.text)
except Exception as e:
    print("ERROR:", e)
