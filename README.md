
# 简单企业知识库 Agent

## 运行步骤
1. 安装依赖
pip install -r requirements.txt

2. 启动服务
python app.py

3. 测试接口
POST http://127.0.0.1:5000/ask
body:
{
    "question": "公司制度是什么？"
}
