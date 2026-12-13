#!/usr/bin/env python3
"""Optional, one-time Wix media migration. Run locally before retiring the old site."""
from pathlib import Path
from urllib.request import Request, urlopen
from concurrent.futures import ThreadPoolExecutor

BASE = 'https://static.wixstatic.com/media/'
FILES = {
    'federico.jpg': '0b1c9e_7b556a9e78cb4bc498a30378005a9666~mv2.jpg',
    'samuel.jpg': '0b1c9e_dd5897ebb13a40d5a6464708b852644f~mv2.jpe',
    'ari.jpg': '0b1c9e_e54b6c87c97a4d43adf71bf873f22494~mv2.jpeg',
    'zekang.jpg': '0b1c9e_6d5eb3922fc24035a5af63fad2f30c65~mv2.jpg',
    'anubhav.jpg': '0b1c9e_bc439a8983e444f0af5563790b3451f1~mv2.jpg',
    'willa.jpg': '0b1c9e_6a4b6831a0c34adc8642e813aefa0943~mv2.jpeg',
    'gabi.jpg': '0b1c9e_ea59505adab44ee899c48b485bab1500~mv2.jpeg',
    'qualifying.jpg': '0b1c9e_26a34c2793704e82b834ccae65ca8b28~mv2.jpeg',
    'hike.jpg': '0b1c9e_4c85b4dfed314d189f59220b12d0550a~mv2.jpeg',
    'farewell.jpg': '0b1c9e_6f6a1e1f75bb44d0ab2e2157594a817d~mv2.jpeg',
    'farewell-2.jpg': '0b1c9e_b3bdeb9faee2436fac31969e6b626511~mv2.jpeg',
    'group.jpg': '0b1c9e_8858e26dd38a4eb3989d9b280a10da46~mv2.jpeg',
    'earthquake.png': '0b1c9e_b4234b10246e47a3a7dfda18144da307~mv2.png',
    'fluid.png': '0b1c9e_ec05ec8d66264c26acd48146732ffd09~mv2.png',
    'computing.png': '0b1c9e_8c162935b3e343ebbb1d5c127b19c575~mv2.png',
    'original-home.jpg': '0b1c9e_4a209cea83734b62af46aaf3497ef2d6~mv2.jpg',
}
OUT = Path(__file__).resolve().parent / 'assets'
OUT.mkdir(exist_ok=True)

def download(item):
    filename, remote = item
    dest = OUT / filename
    if dest.exists():
        return (True, f'SKIP {filename} (already exists)')
    try:
        req = Request(BASE + remote, headers={'User-Agent':'Mozilla/5.0', 'Accept':'image/png,image/jpeg,image/*'})
        with urlopen(req, timeout=30) as r:
            data = r.read()
        if filename.endswith('.png') and not data.startswith(b'\x89PNG\r\n\x1a\n'):
            raise ValueError('Response is not PNG; export manually from Wix')
        if filename.endswith('.jpg') and not data.startswith(b'\xff\xd8\xff'):
            raise ValueError('Response is not JPEG; export manually from Wix')
        dest.write_bytes(data)
        return (True, f'OK   {filename} ({len(data):,} bytes)')
    except Exception as exc:
        return (False, f'FAIL {filename}: {exc}\n     {BASE+remote}')

if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(download, FILES.items()))
    for ok, msg in results:
        print(msg)
    print(f'\n{sum(ok for ok,_ in results)}/{len(results)} files present or retrieved.')
    print('Open index.html again to see the photographs. Review image permissions before publishing.')
    if not all(ok for ok,_ in results):
        print('For failed items, export the originals from Wix Media Manager and save with the indicated filenames in assets/.')
        raise SystemExit(1)
