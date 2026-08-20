from models import get_lc_model_client

# 获取大模型客户端
client = get_lc_model_client()

# 原始的提示词模板
prompt_template = "你是一个专业的程序员，使用通俗易懂的语言解释一下{text}的意思"
'''
    填充提示词-方法1.直接替换
'''
fact_text = "langchain"
prompt = prompt_template.format(text=fact_text)
print(prompt)

# 调用大模型
result = client.invoke(prompt)
print(result)
print(result.content)
print(client.invoke(prompt_template)) # 当不输入text时，不会发生报错。

# 所以建议使用PromptTemplate，因为当不输入text时，不会发生报错。

'''
    填充提示词-方法2.使用PromptTemplate，当在调用时候不输入text时，会发生报错。
'''
from langchain.prompts import PromptTemplate
prompt2 = PromptTemplate(template=prompt_template, input_variables=["text"])
result2 = client.invoke(prompt2.format(text=fact_text))
print(result2.content)