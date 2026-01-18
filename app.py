from flask import Flask, request, jsonify
import openai

app = Flask(__name__)
openai.api_key = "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"

@app.route("/ask", methods=["POST"])
def ask():
    question = request.json["question"]

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": question}]
    )

    return jsonify({
        "answer": response.choices[0].message.content
    })

app.run()
