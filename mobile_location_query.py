"""
案例2：手机号码归属地查询（代码重构可复用版）
教材：第3章 3.5节 P60-62
查询接口：https://www.ip138.com/mobile.asp?mobile=手机号&action=mobile

任务描述：向手机归属地查询网站发送 GET 请求，打印输出归属地查询结果，
并将获取的响应源代码存储到本地 html 文件中，用浏览器打开确认返回的数据。

任务分析：在查询页面输入手机号点击"查询"后，网址跳转到
https://www.ip138.com/mobile.asp?mobile=手机号&action=mobile，
这是一个典型的 GET 请求：URL 地址为 https://www.ip138.com/mobile.asp，
查询参数分别是 mobile（手机号码）以及 action。

代码重构思路：
将"发送 GET 请求获取网页源码"封装为通用函数 get_html(url, time=10)，
复用性强、简单又快速；使用 parm 参数传递 GET 请求的参数（字典类型），
用 urllib.parse 的 urlencode 函数将其转换为 key=value&key1=value1 形式，
拼接到 URL 地址后；main 函数负责组织参数、调用函数并保存结果到本地 html。
"""

import urllib.parse
import requests


def get_html(url, time=10):
    """发送 GET 请求获取网页源码的通用函数（复用版）"""
    head = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/79.0.3945.88 Safari/537.36"
    }                                            # 设置用户代理，应对简单反爬虫
    try:
        r = requests.get(url, headers=head, timeout=time)   # 发送请求
        r.encoding = r.apparent_encoding                    # 设置返回内容的字符集编码
        r.raise_for_status()                                # 返回的状态码不等于 200 抛出异常
        return r.text                                       # 返回网页的文本内容
    except Exception as error:
        print(error)
        return None


def save_html(text, path):
    """将响应源代码存储到本地 html 文件"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":                       # main 函数，流程控制
    # ⚠️ 将下面的手机号替换为你自己的手机号后重新运行
    PHONE_NUMBER = "18725868135"

    parm = {
        "mobile": PHONE_NUMBER,                  # 准备查询参数：手机号
        "action": "mobile"
    }
    pr = urllib.parse.urlencode(parm)            # 将参数转换为键值对形式
    url = "https://www.ip138.com/mobile.asp?" + pr   # 将查询参数拼接在 URL 地址后

    html = get_html(url)                         # 调用通用函数发送请求并获取源码
    if html:
        print(html)                              # 打印输出返回结果
        save_html(html, "手机归属地查询结果.html")     # 存储响应源代码到本地 html
        print("查询结果已保存到本地：手机归属地查询结果.html")
