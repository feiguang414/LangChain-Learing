from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

from models import get_lc_model_client

# 获取llm客户端
client = get_lc_model_client()

# 原始的提示词模板
prompt_template = "你是一个相声演员，熟悉打油诗、顺口溜的编写，即兴能力强。\n" \
                  " 请按照给出的话题{topic}，进行编写较短的打油诗或顺口溜，要求字数在{words}范围内。"
# 话题
topic = "制定目标积极，实现目标拖延"

# 使用langchain的提示词模板注入参数
prompt = PromptTemplate.from_template(prompt_template).format(topic=topic, words=50)
# 调用llm
response = client.invoke(prompt)
parser = StrOutputParser()
print(parser.invoke(response))

# 目标嗷嗷立，计划唰唰撸，
# 蓝图印脑海，章程心如鼓，
# 要瘦三十斤，想读万卷书，
# 侃侃而谈万千步！（笑）
#
# 次日鼾如雷，醒后眉眼糊，
# 健身卡落灰，计划书喂鼠，
# 雄心尚气粗，实战秒认输，
# 哎呦喂——拖延症在肚里打鼓！