from models import get_lc_model_client
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
# 获取llm客户端
client = get_lc_model_client()

# 聊天模板
chat_template = ChatPromptTemplate.from_messages(
    [
        ("system", "你是一个故事助手，请根据用户输入生成一个故事，故事长度不超过字数{words}"),
        ("user", "请给我讲一个关于向日葵的故事")
    ]
)

# 输出解析器
parser = StrOutputParser()

# 定义链路
chain = chat_template | client | parser

# 调用链路
print(chain.invoke({"words": 400}))

# 从前向日葵总是东张西望。早晨，它的头指向东方晨曦，傍晚又转向西方余晖，日日如此。别人笑话它朝三暮四，心思不定。
# 有一天，太阳听见议论，情绪低落。他问向日葵："你也像他们一样，嫌弃我变动不值得追随吗？"向日葵认真回答："每一天我从你的方向汲取能量来成长。你是我永不动摇的源头，哪怕你藏乌云后几天不见踪影。"
# 太阳很感动。清晨起身时，向日葵站在晨风中等待他升起；当太阳沉入地平线，向日葵还久久注目他消失的方向。太阳终于理解了这份执着。
# 向日葵轻轻告诉所有人："每株植物都需要仰望太阳才能生存，我只是诚实地做着本能而已。"听到这番解释，周围评头论足的邻居陷入沉默。终于，一株曾嘲笑它的叶子惭愧开口："原来......这才是向日葵扬眉吐气的真相呀！"
# 向日葵终于以此反转完成辩论，从此分享它的花语："真正的追随在于心之所向，而非动摇与变化。"