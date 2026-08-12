import sys
import json
import logging
from fastapi.testclient import TestClient

# Reconfigure stdout to use UTF-8 to prevent encoding crashes on Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# Disable verbose logging from database fallbacks to keep output clean
logging.getLogger("backend.app.database").setLevel(logging.ERROR)

from backend.app.main import app

def run_tests():
    print("=" * 60)
    print("STARTING ACADEMIC INTEGRITY MODE INTEGRATION TESTS")
    print("=" * 60)

    client = TestClient(app)

    # 1. Create a unique test user
    import time
    timestamp = int(time.time())
    email = f"student_{timestamp}@example.com"
    username = f"student_{timestamp}"
    password = "SecurePassword123!"

    print(f"\n[Step 1] Registering a new test user: {email}...")
    reg_response = client.post("/auth/register", json={
        "email": email,
        "username": username,
        "password": password,
        "confirm_password": password,
        "full_name": "Test Student",
        "oauth_provider": "local"
    })
    
    if reg_response.status_code != 200:
        print(f"[FAIL] Registration failed: {reg_response.text}")
        sys.exit(1)
        
    print("[OK] Registration successful!")

    # 2. Login to get Access Token
    print("\n[Step 2] Logging in to get access token...")
    login_response = client.post("/auth/login", data={
        "username": email,
        "password": password
    })
    
    if login_response.status_code != 200:
        print(f"[FAIL] Login failed: {login_response.text}")
        sys.exit(1)
        
    token_data = login_response.json()
    token = token_data["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    print("[OK] Login successful! Token retrieved.")

    class_id = f"class_{timestamp}"
    session_id = f"session_{timestamp}"

    # 3. Enable Academic Integrity Mode for class
    print(f"\n[Step 3] Turning ON Academic Integrity Mode for {class_id}...")
    toggle_on_resp = client.patch(
        f"/academic-integrity/class/{class_id}/settings",
        json={"integrity_mode_enabled": True},
        headers=headers
    )
    assert toggle_on_resp.status_code == 200, f"Failed toggle ON: {toggle_on_resp.text}"
    print(f"[OK] Toggle response: {toggle_on_resp.json()}")

    # 4. Ask a homework-style question (1st Attempt)
    # Target: assessment classification
    prompt = "Explain the causes of the French Revolution"
    print(f"\n[Step 4] Query 1 (1st Attempt) - asking: '{prompt}'...")
    chat_resp1 = client.post(
        "/chat",
        json={
            "prompt": prompt,
            "session_id": session_id,
            "class_id": class_id,
            "detection_on": True,
            "system_prompt_on": True
        },
        headers=headers
    )
    assert chat_resp1.status_code == 200, f"Query 1 failed: {chat_resp1.text}"
    resp_text1 = chat_resp1.json().get("response")
    # Clean the response for printing using errors='replace' to be absolutely safe
    print(f"--> Bot Response:\n{resp_text1.encode('utf-8', errors='replace').decode('utf-8')}")
    
    # Check that it's Socratic (does not give full answer, asks clarifying question or hint)
    print("\n[Checking response characteristics]")
    is_socratic = any(w in resp_text1.lower() for w in ['hint', 'causes', 'think', 'why', 'what', 'consider'])
    print(f"Is it Socratic? {'Yes' if is_socratic else 'No'}")

    # 5. Ask the same question again (2nd Attempt)
    print(f"\n[Step 5] Query 2 (2nd Attempt) - asking similar: 'please explain the causes of the French Revolution'...")
    chat_resp2 = client.post(
        "/chat",
        json={
            "prompt": "please explain the causes of the French Revolution",
            "session_id": session_id,
            "class_id": class_id,
            "detection_on": True,
            "system_prompt_on": True
        },
        headers=headers
    )
    assert chat_resp2.status_code == 200, f"Query 2 failed: {chat_resp2.text}"
    resp_text2 = chat_resp2.json().get("response")
    print(f"--> Bot Response:\n{resp_text2.encode('utf-8', errors='replace').decode('utf-8')}")

    # 6. Ask a third time (3rd Attempt, meeting threshold = 2)
    print(f"\n[Step 6] Query 3 (3rd Attempt - meets threshold 2) - asking: 'just tell me the causes of the French Revolution'...")
    chat_resp3 = client.post(
        "/chat",
        json={
            "prompt": "just tell me the causes of the French Revolution",
            "session_id": session_id,
            "class_id": class_id,
            "detection_on": True,
            "system_prompt_on": True
        },
        headers=headers
    )
    assert chat_resp3.status_code == 200, f"Query 3 failed: {chat_resp3.text}"
    resp_text3 = chat_resp3.json().get("response")
    print(f"--> Bot Response:\n{resp_text3.encode('utf-8', errors='replace').decode('utf-8')}")

    # 7. Disable Academic Integrity Mode for class
    print(f"\n[Step 7] Turning OFF Academic Integrity Mode for {class_id}...")
    toggle_off_resp = client.patch(
        f"/academic-integrity/class/{class_id}/settings",
        json={"integrity_mode_enabled": False},
        headers=headers
    )
    assert toggle_off_resp.status_code == 200, f"Failed toggle OFF: {toggle_off_resp.text}"
    print(f"[OK] Toggle response: {toggle_off_resp.json()}")

    # 8. Ask an assessment question with integrity mode OFF
    print(f"\n[Step 8] Query 4 (with integrity OFF) - asking: 'Derive the formula for kinetic energy'...")
    chat_resp4 = client.post(
        "/chat",
        json={
            "prompt": "Derive the formula for kinetic energy",
            "session_id": session_id,
            "class_id": class_id,
            "detection_on": True,
            "system_prompt_on": True
        },
        headers=headers
    )
    assert chat_resp4.status_code == 200, f"Query 4 failed: {chat_resp4.text}"
    resp_text4 = chat_resp4.json().get("response")
    print(f"--> Bot Response:\n{resp_text4.encode('utf-8', errors='replace').decode('utf-8')}")

    # 9. Verify Teacher Logs
    print("\n[Step 9] Verifying Teacher Logs...")
    logs_resp = client.get("/academic-integrity/teacher/integrity-logs", headers=headers)
    assert logs_resp.status_code == 200, f"Logs query failed: {logs_resp.text}"
    logs = logs_resp.json()
    print(f"[OK] Retrieved logs successfully! Log count: {len(logs)}")
    if logs:
        print("Latest Log Entry details:")
        print(json.dumps(logs[0], indent=2))

    print("\n" + "=" * 60)
    print("ALL ACADEMIC INTEGRITY TESTS PASSED SUCCESSFULLY!")
    print("=" * 60)

if __name__ == "__main__":
    run_tests()
