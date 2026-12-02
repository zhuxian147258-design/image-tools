# -*- coding: utf-8 -*-
import asyncio, edge_tts
async def main():
    vs = await edge_tts.list_voices()
    for v in vs:
        if v["Locale"].startswith("zh"):
            print(v["ShortName"], "|", v.get("Gender"), "|", v.get("Locale"))
asyncio.run(main())
