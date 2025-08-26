import requests
import json
import os

def getAllEquipment():
    url = "https://gxpt.dlut.edu.cn/control/equipment"
    
    headers = {
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7',
        'Cache-Control': 'no-cache',
        'Connection': 'keep-alive',
        'Pragma': 'no-cache',
        'Referer': 'http://localhost:8080/',
        'Sec-Fetch-Dest': 'empty',
        'Sec-Fetch-Mode': 'cors',
        'Sec-Fetch-Site': 'cross-site',
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1',
        'route': 'stark',
        'token': '1d29e3f0-5bdd-11f0-8ac6-1daa97beb62d',
        'x-friday-version': 'web'
    }
    
    params = {
        'source_name': 'dlut',
        "keywords": '测试仪器',  # 可以根据需要修改关键词
        'limit[]': [0, 100]  # 初始请求，获取前100条,
    }
    
    # 第一次请求，获取总数和第一批数据
    response = requests.get(url, headers=headers, params=params)
    response.encoding = 'utf-8'
    if response.status_code != 200:
        print(f"请求失败，状态码: {response.status_code}")
        return []
    
    result = response.json()
    total = result.get('total', 0)
    all_equipment = result.get('data', [])
    
    print(f"共有 {total} 条仪器数据，已获取 {len(all_equipment)} 条")
    
    # # 如果数据超过100条，需要分批次获取剩余数据
    offset = 100
    while offset < total:
        params['limit[]'] = [offset, 100]
        response = requests.get(url, headers=headers, params=params)
        
        if response.status_code == 200:
            batch_result = response.json()
            batch_data = batch_result.get('data', [])
            all_equipment.extend(batch_data)
            print(f"已获取 {len(all_equipment)}/{total} 条数据")
        else:
            print(f"获取第 {offset}-{offset+100} 条数据失败")
            
        offset += 100
    
    print(f"共获取到 {len(all_equipment)} 条仪器数据")
    # with open('./all.txt', 'w',encoding='utf-8') as f:
    #     f.write(json.dumps(all_equipment))
    
    return all_equipment
    

def get_access_token(appid, secret):
    url = f"https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid={appid}&secret={secret}"
    res = requests.get(url).json()
    print(f"获取到的access_token: {res}")
    return res["access_token"]


def generate_qrcode(access_token, scene, file_path="qrcode.png"):
    url = f"https://api.weixin.qq.com/wxa/getwxacodeunlimit?access_token={access_token}"
    payload = {
        "scene": scene,          
        "page": "pages/index/index"
    }
    res = requests.post(url, json=payload)
    # 修改为二进制写入模式
    with open(file_path, "wb") as f:
        f.write(res.content)
    print(f"二维码已保存为 {file_path}")
    
    
def generateAll(access_token):
    all_equipment = getAllEquipment()
    os.makedirs("./qrCode", exist_ok=True)
    for item in all_equipment:
        generate_qrcode(access_token, f"eqId={item['id']}", f"./qrCode/{item['name']}.png")


if __name__ == "__main__":
    APPID = "wx1b34ba7b2babae21"
    SECRET = "583260a9297c73f5d4b55c78d7cc1b75"
    PAGE = "pages/index/index"
    token = get_access_token(APPID, SECRET)
    generateAll(token)
    # generate_qrcode(token, PAGE, SCENE)
