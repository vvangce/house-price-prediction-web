import os
from dotenv import load_dotenv
# 从 flaskProject/ 往上一级找 myflask2/.env
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

from flask import Flask, request, render_template, session, jsonify
import pandas as pd
import numpy as np
from service import predict, get_location,aigc_gen
import sys

app = Flask(__name__)
app.secret_key = 'myflask'


@app.route('/')
def hello_world():
    return render_template("index.html")

@app.route('/predict', methods=["post"])
def get_parameter():
    """获取参数并加工"""
    col= ['经度', '纬度', '建筑面积', '建成年代', '楼层层数', '室', '厅', '厨', '卫', '房屋朝向_东北',
     '房屋朝向_东', '房屋朝向_北', '房屋朝向_西北', '房屋朝向_西', '房屋朝向_西南', '房屋朝向_南', '房屋朝向_东南',
     '所在楼层_中楼层', '所在楼层_低楼层', '所在楼层_高楼层', '户型结构_复式', '户型结构_平层', '户型结构_错层',
     '建筑类型_塔楼', '建筑类型_平房', '建筑类型_板塔结合', '建筑类型_板楼', '装修情况_其他', '装修情况_毛坯',
     '装修情况_简装', '装修情况_精装', '配备电梯_无', '配备电梯_有', '房屋用途_写字楼', '房屋用途_别墅',
     '房屋用途_商业', '房屋用途_商住两用', '房屋用途_普通住宅', '房权所属_共有', '房权所属_非共有']
    x = pd.DataFrame(np.zeros((1,len(col))), columns=col)
    x['经度'] = get_location(request.values.get("buildings_name"))[0]
    x['纬度'] = get_location(request.values.get("buildings_name"))[1]
    x['建筑面积'] = float(request.values.get("s"))
    x['建成年代'] = float(request.values.get("build_time"))
    x['楼层层数'] = float(request.values.get("total_floor"))
    x['室'] = float(request.values.get("house_room")[:1])
    x['厅'] = float(request.values.get("house_room")[2:3])
    x['厨'] = float(request.values.get("house_room")[4:5])
    x['卫'] = float(request.values.get("house_room")[6:7])
    for i in request.values.getlist("orientation"):
        x[f"房屋朝向_{i}"] = 1.0
    x[f"所在楼层_{request.values.get('floor')}"] = 1.0
    x[f"户型结构_{request.values.get('house_structure')}"] = 1.0
    x[f"建筑类型_{request.values.get('build_type')}"] = 1.0
    x[f"装修情况_{request.values.get('decoration')}"] = 1.0
    x[f"配备电梯_{request.values.get('lift')}"] = 1.0
    x[f"房屋用途_{request.values.get('usage_house')}"] = 1.0
    x[f"房权所属_{request.values.get('ownership_house')}"] = 1.0
    session['last_price'] = predict(x)
    session["buildings_name"] = request.values.get("buildings_name")
    return {"price": session['last_price']}

@app.route('/aigc',methods=['get'])
def aigc():
    price = session.get('last_price')
    buildings_name=session.get("buildings_name")
    if price is None:
        return "还没有进行过价格预测。"
    result = aigc_gen(price,buildings_name)
    return render_template("aigc.html", result=result, price=price, name=buildings_name)



@app.route('/predict',methods=['get'])
def pre_pg():
    return render_template("predict.html")

@app.route('/welcome',methods=['get'])
def welcome():
    return render_template("welcome.html")




print(sys.path)
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=9999, debug=True)