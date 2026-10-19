
import joblib
from mysql_query import query
import re
import os
from openai import OpenAI



def predict(x):
    model = joblib.load("./static/models/gbdt.model")
    return model.predict(x)[0]


def get_location(name):
    # 根据用户输入的小区，返回经纬度
    sql = "select * from name2location where 楼盘名称=%s"
    res = query(sql, name)
    return res[1], res[2]


def aigc_gen(price,buildings_name):
    client = OpenAI(
        api_key=os.getenv('DEEPSEEK_API_KEY'),
        base_url="https://api.deepseek.com")
    response = client.chat.completions.create(
        model="deepseek-v4-flash",
        messages=[
                {"role": "user",
                "content":f"某市{buildings_name}价格为{price}万元，请根据小区所在地理位置，结合某市自然资源和规划局颁布的2035国土空间规划，"
                        f"给出该二手房产的未来价值和投资建议。文中城市统一称为某市，数据平台统一称为某链，"
                        f"不输出真实城市或平台名称。"},
            ],
        stream=True
    )
    result = ""
    for chunk in response:
        if chunk.choices[0].delta.content:
            result += chunk.choices[0].delta.content
    return result


def soften_response(text):
    # 常见绝对词汇及其替换
    replacements = {
        "一定": "可能",
        "必然": "有可能",
        "毫无疑问": "在一定条件下",
        "注定": "倾向于",
        "肯定会": "预计可能会",
        "极具": "具备一定",
        "绝对": "相对",
        "百分之百": "很大可能"
    }

    for word, repl in replacements.items():
        text = re.sub(re.escape(word), repl, text)

    return text
