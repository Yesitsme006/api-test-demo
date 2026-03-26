import requests

url = "https://httpbin.org/get"
params = {"name": "Wuhan"}
response = requests.get(url, params=params)
assert response.status_code == 200, f"状态码错误，期待200,实际{response.status_code}"
data = response.json()
assert data["args"]["name"] == "Wuhan", f"返回数据错误，期望Wuhan,实际{data['args']['name']}"
print("测试通过！")
