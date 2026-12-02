# -*- coding: utf-8 -*-
import asyncio, os
from edge_tts import Communicate
TEXT = "画完自己盯着看了半天……气质这块算对上了，就是比我想的更像好人了一点。"
OUTDIR = r"C:\deep seek\img-edit\voice_samples"
os.makedirs(OUTDIR, exist_ok=True)
CANDS = [
    ("F_TW_HsiaoYu",   "zh-TW-HsiaoYuNeural",   "+0%", "+0Hz"),
    ("G_TW_HsiaoChen", "zh-TW-HsiaoChenNeural", "+0%", "+0Hz"),
    ("H_xiaoyi_慢一点","zh-CN-XiaoyiNeural",    "-5%", "+2Hz"),
]
async def main():
    for tag, voice, rate, pitch in CANDS:
        out = os.path.join(OUTDIR, f"{tag}.mp3")
        try:
            c = Communicate(TEXT, voice=voice, rate=rate, pitch=pitch)
            await c.save(out)
            print("OK", tag, os.path.getsize(out), flush=True)
        except Exception as e:
            print("FAIL", tag, e, flush=True)
asyncio.run(main())
