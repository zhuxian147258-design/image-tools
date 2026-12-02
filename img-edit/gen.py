# -*- coding: utf-8 -*-
"""Generate the revised character with Zhipu GLM-Image (text-to-image)."""
import json, sys, time, urllib.request, os

KEY = "d11b8738de174a71952d85f4eec09147.vxb7O3W9suH6uQ5d"
URL = "https://open.bigmodel.cn/api/paas/v4/images/generations"

prompt = (
    "日系二次元插画，柔和淡彩水彩质感，唯美半身肖像：一位浅粉色长发的少女，"
    "粉色双马尾扎在耳朵两旁的侧边（低低的双侧马尾），发量丰盈蓬松，"
    "头发是明显的大波浪卷发，发丝一层层卷曲、发尾卷翘，刘海微卷有空气感；"
    "冰蓝色的大眼睛，眼神温柔安静；身穿银白色西装外套，白色蕾丝内搭，"
    "颈部戴白色蕾丝choker和两条细十字架项链；淡蓝白色水彩背景，"
    "四周点缀粉色花朵、复古时钟、水晶宝石、星星和十字架装饰；柔和粉彩光影，"
    "精致细腻的线稿，浅色系，竖向构图。"
)

def gen(watermark, size, model="glm-image", out="out.png"):
    body = json.dumps({
        "model": model,
        "prompt": prompt,
        "size": size,
        "quality": "hd",
        "watermark_enabled": watermark,
        "user_id": "dsh-image-edit",
    }).encode("utf-8")
    req = urllib.request.Request(URL, data=body, headers={
        "Authorization": "Bearer " + KEY,
        "Content-Type": "application/json",
    })
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            data = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        print("HTTP ERROR", e.code, e.read().decode("utf-8", "ignore"))
        return None
    img_url = data["data"][0]["url"]
    print("URL:", img_url)
    urllib.request.urlretrieve(img_url, out)
    print("saved", out, os.path.getsize(out))
    return out

if __name__ == "__main__":
    watermark = sys.argv[1].lower() == "true" if len(sys.argv) > 1 else False
    out = sys.argv[2] if len(sys.argv) > 2 else "out.png"
    model = sys.argv[3] if len(sys.argv) > 3 else "glm-image"
    size = sys.argv[4] if len(sys.argv) > 4 else "1088x1472"
    gen(watermark, size, model, out)
