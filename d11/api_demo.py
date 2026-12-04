import requests
import json 
def fetch_echo(city):
    r=requests.get("https://httpbin.org/get",params={"city":city},timeout=10)
    print(r.json()["args"])
    pass

def fetch_json():
    r=requests.get("https://httpbin.org/get",timeout=10)
    r.raise_for_status()
    data=r.json()
    with open("sample.josn","w",encoding="utf-8") as f:
        json.dump(data,f,ensure_ascii=False,indent=2)
    pass

def fetch_404():
        
        rs=requests.get("https://httpbin.org/status/404",timeout=10)
        try:
             rs.raise_for_status()
        except requests.exceptions.HTTPError:
             print("这个地址不存在")
             

def post_note(text):
    rst=requests.post("https://httpbin.org/post",data={"note": text},timeout=10)
    print(rst.json()["form"])
    pass

def main():
    fetch_echo("上海")
    fetch_json()
    fetch_404()
    post_note("hello")    
    pass

if __name__=="__main__":
    main()