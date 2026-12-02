#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Jiang Xianlan (浔澜) 语言模块 — edge-tts 女声自然语音合成

用法：
  python tts_jiang.py "你想让浔澜说的话" [输出文件.wav]
  不传输出文件时默认写到 C:\deep seek\img-edit\jiang_voice.wav

依赖：edge-tts（已安装），无需 ffmpeg，直接输出 PCM/WAV，OneBot/CQ 码可直接用。
"""

import asyncio
import sys
import os
from edge_tts import Communicate

# 浔澜专用语音：自然女声，中文大陆
VOICE = "zh-CN-XiaoyiNeural"
# 备选：若 Xiaoyi 风格不合适，可切 zh-CN-XiaoxiaoNeural（更甜）/ zh-CN-YunyangNeural（更成熟）

OUTPUT_DIR = r"C:\deep seek\img-edit"
DEFAULT_OUT = os.path.join(OUTPUT_DIR, "jiang_voice.wav")


async def speak(text: str, out: str) -> None:
    communicate = Communicate(text, voice=VOICE)
    await communicate.save(out)


def main() -> None:
    if len(sys.argv) < 2:
        print("用法：python tts_jiang.py \"说话内容\" [输出.wav]")
        sys.exit(1)

    text = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) >= 3 else DEFAULT_OUT

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    asyncio.run(speak(text, out))
    print(f"✅ 已生成语音：{out}")


if __name__ == "__main__":
    main()
