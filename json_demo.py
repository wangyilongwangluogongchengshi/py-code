import json

json_string = '{"name": "John", "age": 30, "city": "New York"}'

# 将 JSON 字符串转换为 Python 对象
dataObj = json.loads(json_string)

print(dataObj)

print(json.dumps(dataObj, indent=4,ensure_ascii=False))  # 将 Python 对象转换为 JSON 字符串，并格式化输出