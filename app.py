from flask import Flask, render_template, request
from openai import OpenAI
import os

client = OpenAI()  # key will be read from environment variable

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    response_text = ""
    if request.method == "POST":
        user_input = request.form["user_input"]
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": user_input}
            ]
        )
        response_text = completion.choices[0].message.content
    return render_template("index.html", response=response_text)

if __name__ == "__main__":
    app.run(debug=True)
