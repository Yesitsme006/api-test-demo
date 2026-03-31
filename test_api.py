import pytest
import requests
@pytest.mark.parametrize("city", ["Wuhan", "Beijing", "Shanghai"])
@pytest.mark.parametrize("num", [1, 2, 3])
def test_httpbin_get(city,num):
	url = "https://httpbin.org/get"
	params = {"name":city,"num":num}
	response = requests.get(url,params=params)
	assert response.status_code == 200
	data = response.json()
	assert data["args"]["name"]==city
	assert int(data["args"]["num"])==num
	print("测试通过")
	assert "application/json"in response.headers["Content-Type"]
def test_httpbin_post():
	import requests
	url = "https://httpbin.org/post"
	payload = {"key":"value"}
	response = requests.post(url,json=payload)
	assert response.status_code==200
	data = response.json()
	assert data["json"]["key"]=="value"
	print("POST测试通过")
def test_status_200():
	url = "https://httpbin.org/get"
	response = respuests.get(url)
	assert response.status_code == 200,"接口请求失败，状态码非200"
