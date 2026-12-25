# 大数据采集与处理 - 实验1 静态网页爬取

使用 `requests` 库完成的两个静态网页爬取案例（代码重构可复用版），对应教材第3章：
- 案例1：QQ表情包图片下载（3.4节 P57-60）
- 案例2：手机号码归属地查询（3.5节 P60-62）

## 环境依赖

```bash
pip install -r requirements.txt
```

## 文件说明

| 文件 | 说明 |
|------|------|
| `qq_emoji_download.py` | 案例1：QQ表情包图片下载，图片保存到 `images/` 目录 |
| `mobile_location_query.py` | 案例2：手机归属地查询，结果保存到 `手机归属地查询结果.html` |
| `images/` | 案例1下载的 3 张表情包图片 |
| `手机归属地查询结果.html` | 案例2查询结果页面 |

## 运行方式

```bash
python qq_emoji_download.py
python mobile_location_query.py
```

## 核心实现思路

1. **代码重构可复用版**：将通用逻辑封装为函数，调用代码和通用函数分离。
   - 案例1：`get_image(url)` 获取图片二进制数据 + `save_image(path, content)` 保存图片，`main` 函数控制流程。
   - 案例2：`get_html(url, time=10)` 发送 GET 请求获取网页源码（设置 User-Agent 用户代理应对反爬），`save_html` 保存结果到本地 html。
2. **发送请求**：`requests.get(url, timeout=10)` / `requests.get(url, headers=head, timeout=time)`。
3. **异常处理**：`try…except` 捕获网络异常，`r.raise_for_status()` 检查状态码。
4. **编码处理**：`r.encoding = r.apparent_encoding` 解决中文乱码。

## 运行结果

- 案例1：成功下载 3 张表情包图片到 `images/` 目录。
- 案例2：查询手机号 18725868135（教材示例号）→ 重庆 / 中国移动 / 区号 023 / 邮编 400000，结果已保存为本地 html。

> 注：运行案例2前，请把 `mobile_location_query.py` 中的 `PHONE_NUMBER` 改成自己的手机号。
