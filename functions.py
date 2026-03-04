import datetime
import requests
import pickle

upload_url = "https://xxcapp.xidian.edu.cn/ncov/wap/default/save"
default_headers = {
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Accept-Encoding": "gzip, deflate, br",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
    "User-Agent": "Mozilla/5.0 (Windows NT 11.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36 Edg/92.0.902.55",
    "X-Requested-With": "XMLHttpRequest",
    "Origin": "https://xxcapp.xidian.edu.cn",
    "Referer": "https://xxcapp.xidian.edu.cn/ncov/wap/default/index"
}
upload_information = {
    "szgjcs": "",
    "szcs": "",
    "szgj": "",
    "zgfxdq": "0",
    "mjry": "0",
    "csmjry": "0",
    "tw": "2",
    "sfcxtz": "0",
    "sfjcbh": "0",
    "sfcxzysx": "0",
    "qksm": "",
    "sfyyjc": "0",
    "jcjgqr": "0",
    "remark": "",
    "address": "",
    "geo_api_info": "{\"type\":\"complete\",\"position\":{\"Q\":35.924607476129,\"R\":115,\"lng\":1173,\"lat\":607},\"location_type\":\"html5\",\"message\":\"Get+geolocation+success.Convert+Success.Get+address+success.\",\"accuracy\":99,\"isConverted\":true,\"status\":1,\"addressComponent\":{\"citycode\":\"0538\",\"adcode\":\"370923\",\"businessAreas\":[],\"neighborhoodType\":\"\",\"neighborhood\":\"\",\"building\":\"\",\"buildingType\":\"\",\"street\":\"西山路\",\"streetNumber\":\"275号\",\"country\":\"中国\",\"province\":\"山东省\",\"city\":\"泰安市\",\"district\":\"东平县\",\"towncode\":\"370923002000\",\"township\":\"东平街道\"},\"formattedAddress\":\"山东省泰安市东平县东平街道西山路275号\",\"roads\":[],\"crosses\":[],\"pois\":[],\"info\":\"SUCCESS\"}",
    "area": "",
    "province": "",
    "city": "",
    "sfzx": "0",
    "sfjcwhry": "0",
    "sfjchbry": "0",
    "sfcyglq": "0",
    "gllx": "",
    "glksrq": "",
    "jcbhlx": "",
    "jcbhrq": "",
    "bztcyy": "",
    "sftjhb": "0",
    "sftjwh": "0",
    "sfjcjwry": "0",
    "jcjg": "",
    "date": "20220824",
    "uid": "445683",
    "created": "1661316624",
    "id": "12227944",
    "gwszdd": "",
    "sfyqjzgc": "",
    "jcqzrq": "",
    "sfjcqz": "",
    "jrsfqzys": "",
    "jrsfqzfy": "",
    "szsqsfybl": "0",
    "sfsqhzjkk": "",
    "sqhzjkkys": "",
    "sfygtjzzfj": "",
    "gtjzzfjsj": "",
    "ismoved": "0"
}


def get_cookie_from_web(student_id, password):
    cookie_file_path = 'cookie.inf'
    print("程序网络检验开始")
    try:
        requests.get("https://xxcapp.xidian.edu.cn/site/ncov/xidiandailyup", timeout=5)
    except:
        print("程序错误：无法连接网络")
        return False
    print("程序网络检验:成功")

    print("程序cookie检验")
    login_check_headers = {
        "Accept": "application/json, text/plain, */*",
        "Accept-Encoding": "gzip, deflate, br",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/104.0.0.0 Safari/537.36",
        "X-Requested-With": "XMLHttpRequest"
    }
    login_check_url = "https://xxcapp.xidian.edu.cn/uc/wap/login/check"
    r = requests.post(login_check_url, data={"username": student_id, "password": password}, headers=login_check_headers)
    if r.status_code == 200:
        if r.json()['e'] == 0:
            f = open(cookie_file_path, 'wb')
            pickle.dump(r.cookies, f)
            print("程序cookie检验:成功")
            return True
        else:
            print(r.json()['m'])
            print("程序错误：post成功，得到错误响应，请检查密码与学号")
            return False
    else:
        print("程序错误：post失败，无法得到有效响应")


def get_cookie_from_local():
    f = open("cookie.inf", 'rb')
    return pickle.load(f)


def upload():
    now = datetime.datetime.now()
    upload_information['date'] = now.strftime("%Y%m%d")

    r = requests.post(upload_url, cookies=get_cookie_from_local(), headers=default_headers, data=upload_information)
    print("上传开始")
    print(datetime.datetime.now())
    print(r.text)
    if r.json()['e'] == 0:
        print("上报成功")
        print("上传结束")
        return True
    else:
        print("上传失败")
        print("失败原因",r.json()['m'])
        print("上传结束")
        return False
