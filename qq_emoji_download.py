"""
案例1：QQ表情包图片下载（代码重构可复用版）
教材：第3章 3.4节 P57-60
目标网站：http://www.bspider.top/yh31/（表情党）

任务描述：任意下载多张表情包图片到本地磁盘指定目录。
要求采用函数形式进行代码封装，调用代码和通用函数分离。

代码重构思路（教材 3.4.3 第4步）：
将"获取图片二进制数据"和"图片保存"分别抽出为两个可复用的函数：
  - get_image(url)：发送 GET 请求获取图片二进制数据
  - save_image(path, content)：将二进制数据写入本地文件
再通过 main 函数控制流程，把数据的输入输出和复用函数组合起来形成整体。
"""

import os
import requests


def get_image(url):
    """获取单个图片的二进制数据"""
    try:
        r = requests.get(url, timeout=10)   # 发送请求，设置超时时间 10 秒
        r.raise_for_status()                # 非正常状态码 200 时，抛出异常
        return r.content                    # 返回图片的二进制数据
    except Exception as err:
        print(err)
        return None


def save_image(path, content):
    """图片保存：path 图片的全路径，content 图片的二进制数据"""
    with open(path, "wb") as f:             # 创建文件，支持二进制类型写入
        f.write(content)                    # 写入图片文件


if __name__ == "__main__":                      # main 函数，流程控制
    # 表情包 URL 地址列表（从表情党网站 img 标签的 src 属性获取，
    # src 中的地址不完整，需要用域名 http://www.bspider.top 作为前缀拼接）
    url_list = [
        "http://www.bspider.top/static/yh31/images/202103302056530751.gif",
        "http://www.bspider.top/static/yh31/images/202103182029425871.jpg",
        "http://www.bspider.top/static/yh31/images/202103302125467574.gif",
    ]
    save_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")
    os.makedirs(save_dir, exist_ok=True)        # 设置保存目录，必须确保目录存在

    for url in url_list:                        # 循环遍历处理多张图片
        imag_content = get_image(url)           # 获取图片二进制数据
        if imag_content:                        # 判断响应状态码为 200 才保存
            file_name = url.split("/")[-1]      # 从 URL 地址中获取原始图片文件名
            path = os.path.join(save_dir, file_name)  # 文件全路径
            save_image(path, imag_content)      # 保存图片到本地
            print("已下载：", path)
        else:
            print("下载失败：", url)
    print("QQ表情包下载完成！")
