
from flask import Flask, request, jsonify

app = Flask(__name__)

# 简单知识库（可自行扩展）
knowledge_base = {
    "公司制度": "公司实行早九晚六工作制，周末双休。",
    "报销流程": "请在OA系统提交报销申请，并附上发票。",
    "请假": "请通过系统提交请假申请，由直属领导审批。"
}

def simple_search(query):
    for key in knowledge_base:
        if key in query:
            return knowledge_base[key]
    return "未找到相关信息，请联系管理员。"

@app.route("/ask", methods=["POST"])
def ask():
    data = request.json
    question = data.get("question", "")
    answer = simple_search(question)
    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
