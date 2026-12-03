import json
import urllib.request

URL = "https://raw.githubusercontent.com/picireanu/AI-Engineering-PRO/main/bridge-status.json"

def main():
    with urllib.request.urlopen(URL, timeout=15) as response:
        status = json.loads(response.read(16384))
    if status.get("protocol") != 1:
        raise ValueError("Unsupported update protocol")
    print("GITHUB CONNECTION: OK")
    print("UPDATE AVAILABLE:", status.get("update_available") is True)
    print("No code installed. Approval required for updates.")

if __name__ == "__main__":
    main()
