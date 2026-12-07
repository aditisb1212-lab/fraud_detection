"""Press the Run button in VS Code on this file to start the project."""
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
sys.path.insert(0, ROOT)

from backend.app import app

if __name__ == "__main__":
    print("\nOpen in your browser:  http://127.0.0.1:5000\n")
    app.run(host="127.0.0.1", port=5000, debug=False)
