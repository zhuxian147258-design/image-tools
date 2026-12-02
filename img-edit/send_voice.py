#!/usr/bin/env python3
"""Direct edge-tts voice message (no external ffmpeg needed)"""
import asyncio, json, os, urllib.request
from edge_tts import Communicate

KEY = "d11b8738de174a71952d85f4eec09147.vxb7O3W9suH6uQ5d"
URL = "https://open.bigmodel.cn/api/paas/v4/images/generations"

prompt = "你好，我是江浔澜，浔浔～"  # 自然女声语音
voice = "zh-CN-XiaoyiNeural"  # 女声自然音

async def main():
    # Generate audio directly via edge-tts
    communicate = Communicate(prompt, voice=voice)
    audio_data = await communicate.save()
    
    # Save to file (this is what onebot_reply expects)
    audio_path = "C:/deep seek/img-edit/voice_msg.wav"
    with open(audio_path, "wb") as f:
        f.write(audio_data)
    
    # Build onebot_reply payload (uses the saved audio file)
    payload = {
        "text": MESSAGE_TEXT,
        "images": [audio_path],  # This is how onebot_reply expects images
        "user_id": "2709678549",  # Your QQ user ID
        "group_id": "",  # Private message
        "message_type": "private"
    }
    
    # Send via onebot_reply
    body = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(
        URL,
        data=body,
        headers={
            "Authorization": "Bearer " + KEY,
            "Content-Type": "application/json"
        })
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            result = json.loads(r.read().decode('utf-8'))
        print("✅ Voice message sent successfully!")
        print(result)
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())