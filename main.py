import webbrowser
import os

# HTML file path
file_path = os.path.abspath("index.html")

# Open HTML file in default browser
webbrowser.open(f"file://{file_path}")

print("Opening index.html in your browser...")
