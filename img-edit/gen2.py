# -*- coding: utf-8 -*-
"""Second pass: more explicit twin-tails-beside-ears prompt."""
import json, sys, os
import urllib.request

KEY = "d11b8738de174a71952d85f4eec09147.vxb7O3W9suH6uQ5d"
URL = "https://open.bigmodel.cn/api/paas/v4/images/generations"

prompt = (
    "二次元动漫插画，淡彩色水彩质感，低饱和柔和粉彩，细腻线稿，浅色背景。"
    "主体是一个浅粉色头发的少女，半身肖像。"
    "发型：两个低双马尾，左右各一个，分别扎在两只耳朵的正旁边（耳侧低双马尾），"
    "用浅蓝色缎带扎住，两条马尾都是蓬松的大波浪卷发，卷曲的发束垂落到胸前，"
    "发梢自然卷翘，头顶是微卷的空气刘海。"
    "冰蓝色的大眼睛，温柔安静的神情。"
    "服装：银白色西装外套，内搭白色蕾丝吊带，白色蕾丝choker，两条细链十字架项链。"
    "背景：淡蓝白色水彩，四周点缀粉色花朵、复古怀表、水晶宝石、星星和十字架装饰。"
    "竖版构图。"
)

def gen(watermark, size, model, out):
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
    watermark = sys.argv[1].lower() == "true"
    out = sys.argv[2]
    model = sys.argv[3] if len(sys.argv) > 3 else "glm-image"
    size = sys.argv[4] if len(sys.argv) > 4 else "1088x1472"
    gen(watermark, size, model, out)
