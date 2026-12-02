# -*- coding: utf-8 -*-
import sys, os, asyncio
sys.stdout.reconfigure(encoding='utf-8')
from edge_tts import Communicate
# 江浔澜：18-22岁少女，元气但不做作。
# 注：edge-tts 只能做 rate/pitch 基础调整，幅度一大就明显发假（原来的 +15%/+15Hz
# 听起来像被硬拉升的播音腔）。这里回到接近原声的轻微加快，靠文本本身撑语气。
# 要真正做出"气声/句尾上扬"，得换 CosyVoice2/GPT-SoVITS 克隆音色。
VOICE = "zh-CN-XiaoyiNeural"
RATE = "+4%"
PITCH = "+0Hz"
# 输出路径可由第二个参数指定（hub 每次调用给唯一临时名，避免并发覆盖/读到半截文件）
DEFAULT_OUT = r"C:\deep seek\img-edit\jiang_voice.wav"
OUT = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_OUT
os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
async def main():
    text = sys.argv[1] if len(sys.argv) > 1 else "你好，我是江浔澜"
    communicate = Communicate(text, voice=VOICE, rate=RATE, pitch=PITCH)
    await communicate.save(OUT)
    with open(OUT, "rb") as f: sz = len(f.read())
    print(f"OK {sz} bytes -> {OUT}", flush=True)
asyncio.run(main())