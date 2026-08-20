from models import get_lc_model_client

# 获取大模型的客户端
client = get_lc_model_client()
# print(client.model_name)


# 实现一个故事助手
message = [
    ("system", "你是一个故事助手，请根据用户输入生成一个故事"),
    ("user", "请给我讲一个关于向日葵的故事")
]

result = client.invoke(message)
print(result)
print(result.content)