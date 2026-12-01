import os
import sys
import subprocess
import time
import re

# The canonical port for the backend in this project
BACKEND_PORT = 8000


def _get_pids_on_port(port: int) -> list[int]:
    """
    Use Windows 'netstat -ano' to find all PIDs listening on the given port.
    Returns a list of PIDs.
    """
    pids: list[int] = []
    try:
        result = subprocess.run(
            ["netstat", "-ano"],
            capture_output=True, text=True, timeout=10
        )
        for line in result.stdout.splitlines():
            # Lines look like:
            #   TCP    127.0.0.1:8002    0.0.0.0:0    LISTENING    13996
            if f":{port}" in line and "LISTENING" in line:
                parts = line.strip().split()
                if parts:
                    try:
                        pid = int(parts[-1])
                        if pid > 0:
                            pids.append(pid)
                    except ValueError:
                        pass
    except Exception as e:
        print(f"Warning: netstat failed -- {e}")
    return pids


def _kill_pids(pids: list[int]):
    """Kill a list of process IDs using taskkill."""
    for pid in pids:
        print(f"  -> Killing PID {pid} on port {BACKEND_PORT}...")
        subprocess.run(
            f"taskkill /F /PID {pid}",
            shell=True,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        )


# 1. Terminate existing processes on the backend port and any cloudflared processes
def cleanup():
    print(f"Cleaning up existing processes on port {BACKEND_PORT}...")
    # Kill any lingering cloudflared first
    subprocess.run("taskkill /F /IM cloudflared.exe /T", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # Also kill any old uvicorn/python processes that hold the port
    subprocess.run("taskkill /F /IM python.exe /FI \"WINDOWTITLE eq uvicorn*\"", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Find and kill whichever process is bound to the backend port
    pids = _get_pids_on_port(BACKEND_PORT)
    if pids:
        print(f"Found {len(pids)} process(es) holding port {BACKEND_PORT}:")
        _kill_pids(pids)
        # Small delay for the OS to release the port
        time.sleep(1)
        # Verify port is free
        remaining = _get_pids_on_port(BACKEND_PORT)
        if remaining:
            print(f"Warning: Port {BACKEND_PORT} still held by PIDs {remaining} after kill attempt.")
        else:
            print(f"Port {BACKEND_PORT} is now free.")
    else:
        print(f"Port {BACKEND_PORT} is already free.")

    # Kill any lingering vpython (embedded Python from vscode)
    subprocess.run("taskkill /F /IM vpython.exe /FI \"WINDOWTITLE eq *uvicorn*\"", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


# 2. Start cloudflared tunnel
def start_tunnel():
    print("Starting Cloudflare Tunnel...")
    cloudflared_path = os.path.abspath("cloudflared.exe")
    if not os.path.exists(cloudflared_path):
        print(f"Error: cloudflared.exe not found at {cloudflared_path}")
        return None, None

    log_path = os.path.abspath("cloudflared.log")
    if os.path.exists(log_path):
        try:
            os.remove(log_path)
        except Exception:
            pass

    log_file = open(log_path, "w", encoding="utf-8")
    proc = subprocess.Popen(
        [cloudflared_path, "tunnel", "--url", f"http://127.0.0.1:{BACKEND_PORT}"],
        stdout=log_file,
        stderr=subprocess.STDOUT
    )
    log_file.close()

    # Read log file to extract the quick tunnel URL
    tunnel_url = None
    start_time = time.time()
    while time.time() - start_time < 30:
        time.sleep(0.5)
        if os.path.exists(log_path):
            try:
                with open(log_path, "r", encoding="utf-8", errors="ignore") as f:
                    log_content = f.read()
                match = re.search(r"https://[a-zA-Z0-9\-]+\.trycloudflare\.com", log_content)
                if match:
                    tunnel_url = match.group(0)
                    break
            except Exception:
                pass

    if tunnel_url:
        print(f"Success! Cloudflare Tunnel URL: {tunnel_url}")
        return tunnel_url, proc
    else:
        print("Error: Could not extract Cloudflare Tunnel URL within 30 seconds.")
        proc.terminate()
        return None, None


# 3. Update env files
def update_envs(tunnel_url):
    print("Updating environment files...")
    # Update backend/.env
    backend_env = "backend/.env"
    if os.path.exists(backend_env):
        with open(backend_env, "r", encoding="utf-8") as f:
            content = f.read()

        # Replace the trycloudflare URL anywhere in the .env (covers CORS, API_BASE_URL, FRONTEND_URL)
        content_updated = re.sub(
            r"https://[a-zA-Z0-9\-]+\.trycloudflare\.com",
            tunnel_url,
            content
        )

        # Ensure it has API_BASE_URL and FRONTEND_URL configured
        if "API_BASE_URL=" not in content_updated:
            content_updated += f"\nAPI_BASE_URL={tunnel_url}"
        if "FRONTEND_URL=" not in content_updated:
            content_updated += f"\nFRONTEND_URL={tunnel_url}"

        with open(backend_env, "w", encoding="utf-8") as f:
            f.write(content_updated)

    # Update frontend/.env
    frontend_env = "frontend/.env"
    if os.path.exists(frontend_env):
        with open(frontend_env, "r", encoding="utf-8") as f:
            content = f.read()
        content_updated = re.sub(
            r"https://[a-zA-Z0-9\-]+\.trycloudflare\.com",
            tunnel_url,
            content
        )
        if "VITE_API_BASE_URL=" not in content_updated:
            content_updated += f"\nVITE_API_BASE_URL={tunnel_url}"
        with open(frontend_env, "w", encoding="utf-8") as f:
            f.write(content_updated)


# 4. Publish URL to Firestore
def publish_to_firestore(tunnel_url):
    print("Publishing active URL to Firebase Firestore...")
    service_account_path = "backend/firebase-service-account.json"
    if not os.path.exists(service_account_path):
        print(f"Error: service account file not found at {service_account_path}")
        return

    try:
        import firebase_admin
        from firebase_admin import credentials, firestore

        # Initialize firebase if not already initialized
        if not firebase_admin._apps:
            cred = credentials.Certificate(service_account_path)
            firebase_admin.initialize_app(cred)

        db = firestore.client()
        db.collection("system_config").document("backend_url").set({
            "url": tunnel_url,
            "updated_at": firestore.SERVER_TIMESTAMP
        })
        print("Successfully published URL to Firestore!")
    except Exception as e:
        print(f"Failed to publish to Firestore: {e}")


# 5. Main entrypoint
if __name__ == "__main__":
    cleanup()
    tunnel_url, tunnel_proc = start_tunnel()
    if tunnel_url:
        update_envs(tunnel_url)
        publish_to_firestore(tunnel_url)

    print(f"Starting backend API on port {BACKEND_PORT}...")
    try:
        # Run uvicorn on the canonical BACKEND_PORT
        venv_python = os.path.join(".venv", "Scripts", "python.exe")
        if not os.path.exists(venv_python):
            venv_python = "python"

        # Start uvicorn process
        subprocess.run([venv_python, "-m", "uvicorn", "backend.app.main:app",
                        "--port", str(BACKEND_PORT), "--host", "127.0.0.1",
                        "--reload", "--reload-dir", "backend/app"])
    except KeyboardInterrupt:
        print("Stopping server and tunnel...")
    finally:
        if tunnel_proc:
            print("Terminating Cloudflare Tunnel process...")
            tunnel_proc.terminate()
