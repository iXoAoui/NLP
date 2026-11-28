from flask import Flask, request, jsonify
import os
from openai import OpenAI

app = Flask(__name__)
client = OpenAI(
    api_key=os.environ.get("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

@app.route('/generate', methods=['POST'])
def generate():
    description = request.json.get('description', '')
    if not description:
        return jsonify({'error': 'No description'}), 400
    response = client.chat.completions.create(
        model="qwen-plus",
        messages=[{"role": "user", "content": f"请生成Python代码：{description}"}],
        temperature=0.2,
        max_tokens=500
    )
    code = response.choices[0].message.content.strip()
    return jsonify({'code': code})

if __name__ == '__main__':
    app.run(debug=True, port=5000)