# 我们先来看一下 没有使用异步的情况 模拟一下
import time

async def download_file(url):
    print(f"Starting download from {url}")
    time.sleep(2)  # 模拟下载时间
    print(f"Finished download from {url}")
    
urls = [
    "http://releases.genee.cn/gpui-apps/current.tgz",
    "http://releases.genee.cn/gpui-apps/door-0.1.0.tgz"
]
task = []

for item in urls:
    task.append

