"""One-click approved documentation update test."""
import hashlib
import json
import tempfile
import urllib.request
import zipfile
from pathlib import Path
import updater

URL = "https://raw.githubusercontent.com/picireanu/AI-Engineering-PRO/02d18091220089be3158a33b06b4095ab9f8c846/patch-test/README.txt"
EXPECTED = b"AI Engineering PRO\nGitHub update connection test.\nNo CAD functionality changed.\n"

def main():
    with urllib.request.urlopen(URL, timeout=20) as response:
        data = response.read(4096)
    if data != EXPECTED:
        raise ValueError("Unexpected documentation content")
    target = updater.ROOT / "README.txt"
    if target.read_bytes() == data:
        print("UP TO DATE: documentation test already installed")
        return
    if input("Install documentation update? Type YES: ") != "YES":
        print("Cancelled")
        return
    with tempfile.TemporaryDirectory() as tmp:
        patch = Path(tmp) / "patch.zip"
        with zipfile.ZipFile(patch, "w") as z:
            z.writestr("README.txt", data)
            z.writestr("manifest.json", json.dumps({"files":{"README.txt":hashlib.sha256(data).hexdigest()}}))
        print("BACKUP:", updater.apply_patch(patch))
    print("UPDATE COMPLETE")

if __name__ == "__main__":
    main()
