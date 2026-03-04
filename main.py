import datetime
import json
import functions

config = json.load(open('information.json', 'r', encoding="utf-8"))
functions.get_cookie_from_web(config['id_number'], config['password'])
print("健康卡开始进行填报")
functions.upload()
judge=3
while True:
    now = datetime.datetime.now()
    if now.strftime("%H") == "06" and judge>0:
        config = json.load(open('information.json', 'r', encoding="utf-8"))
        functions.get_cookie_from_web(config['id_number'], config['password'])
        print("健康卡开始进行填报")
        r=functions.upload()
        if r:
            judge=0
        else:
            judge=judge-1
    if now.strftime("%H")=="07" and judge!=3:
        judge=3