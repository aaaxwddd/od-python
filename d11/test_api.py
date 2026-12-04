import requests

r=requests.get("https://httpbin.org/get",params={"city":"shanghai"},timeout=10)

print(r.status_code,r.json()["args"])

rs=requests.get("https://httpbin.org/status/404",timeout=10)
print(rs.status_code,r.ok)

rst=requests.post("https://httpbin.org/post",data={"note": "hello"},timeout=10)
print(rst.json()["form"])