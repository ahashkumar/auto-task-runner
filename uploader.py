from flask import Flask, request
from instagrapi import Client
import tempfile

app = Flask(__name__)
cl = Client()

# Load session (login manually first to generate session.json)
cl.load_settings("session.json")

@app.route("/", methods=["POST"])
def upload_to_instagram():
    caption = request.form.get("caption", "")
    file = request.files["data"]

    # Save the image temporarily
    temp = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
    file.save(temp.name)

    # Upload to Instagram
    cl.photo_upload(temp.name, caption)
    return "✅ Posted successfully", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
