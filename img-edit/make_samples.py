# -*- coding: utf-8 -*-
import asyncio, os, re
from edge_tts import Communicate

TEXT = "画完自己盯着看了半天……气质这块算对上了，就是比我想的更像好人了一点。"
OUTDIR = r"C:\deep seek\img-edit\voice_samples"
os.makedirs(OUTDIR, exist_ok=True)

CANDS = [
    ("A_xiaoyi_自然",      "zh-CN-XiaoyiNeural",     "+0%",  "+0Hz"),
    ("B_xiaoyi_轻快",      "zh-CN-XiaoyiNeural",     "+8%",  "+4Hz"),
    ("C_xiaoxiao_自然",    "zh-CN-XiaoxiaoNeural",   "+0%",  "+0Hz"),
    ("D_xiaoshuang_童声",  "zh-CN-XiaoshuangNeural", "+0%",  "+0Hz"),
    ("E_xiaomo_少女",      "zh-CN-XiaomoNeural",     "+0%",  "+6Hz"),
]

async def main():
    for tag, voice, rate, pitch in CANDS:
        out = os.path.join(OUTDIR, f"{tag}.mp3")
        try:
            c = Communicate(TEXT, voice=voice, rate=rate, pitch=pitch)
            await c.save(out)
            print(f"OK {tag} -> {os.path.getsize(out)} bytes", flush=True)
        except Exception as e:
            print(f"FAIL {tag}: {e}", flush=True)

asyncio.run(main())
