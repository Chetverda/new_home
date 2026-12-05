from pathlib import Path
import json, urllib.request
root=Path(__file__).resolve().parent
for item in json.loads((root/'ozon_images.json').read_text()):
    p=root/item['file']
    if p.exists(): continue
    try:
        req=urllib.request.Request(item['url'],headers={'User-Agent':'Mozilla/5.0','Referer':'https://www.ozon.ru/'})
        with urllib.request.urlopen(req,timeout=12) as res:
            data=res.read()
        if not data.startswith(b'\xff\xd8'): raise ValueError('Ответ не является JPEG')
        p.write_bytes(data); print('OK',p.name)
    except Exception as e: print('Не загружено',item['id'],e)
