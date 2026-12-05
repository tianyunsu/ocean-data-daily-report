# -*- coding: utf-8 -*-
"""11-24 期链接复核：串行 GET，标出 404/410 与 Zenodo Tombstone 迹象。"""
import urllib.request, urllib.error, ssl, time

URLS = [
 'https://www.investxiamen.org.cn/detail/14000.html',
 'https://news.sciencenet.cn/htmlnews/2026/11/574697.shtm',
 'https://marine.copernicus.eu/news/november-2026-release',
 'https://www.shantou.gov.cn/epd/zwgk/tzgg/content/post_2585395.html',
 'https://epaper.tianjinwe.com/tjrb/h5/html5/2026-11/19/content_143082_4028227.htm',
 'https://www.knkx.org/environment/2026-11-10/vancouver-gets-a-factory-for-floating-wave-energy-data-centers',
 'https://zenodo.org/records/24279829',
 'https://zenodo.org/records/23947462/latest',
 'https://doi.org/10.5281/zenodo.24305811',
 'https://doi.org/10.5281/zenodo.24395655',
 'https://doi.org/10.5281/zenodo.24228190',
 'https://doi.org/10.5281/zenodo.24421596',
 'https://doi.org/10.5281/zenodo.24153999',
 'https://doi.org/10.5281/zenodo.24225571',
 'https://doi.org/10.5281/zenodo.24450179',
 'https://doi.org/10.5281/zenodo.24386544',
 'https://doi.org/10.5281/zenodo.24284575',
 'https://doi.org/10.17882/121534',
 'https://doi.org/10.25921/9g24-5784',
 'https://doi.org/10.25919/h2f6-9302',
 'https://doi.org/10.6084/m9.figshare.34004517',
 'https://doi.org/10.22541/essoar.15012546/v1',
 'https://doi.org/10.5194/essd-18-8275-2026',
 'https://doi.org/10.48550/arXiv.2611.24864',
]

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
hdr = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) ocean-daily/1.0'}

for u in URLS:
    status, note = '', ''
    try:
        req = urllib.request.Request(u, headers=hdr)
        with urllib.request.urlopen(req, timeout=20, context=ctx) as r:
            status = r.status
            body = r.read(160000).decode('utf-8', 'ignore')
            low = body.lower()
            if 'tombstone' in low or 'this record has been deleted' in low or '410 gone' in low:
                note = 'TOMBSTONE?'
            if 'zenodo' in u and status == 200 and not note:
                note = 'live'
    except urllib.error.HTTPError as e:
        status = 'HTTP%d' % e.code
        if e.code == 410:
            note = 'GONE-410'
        elif e.code in (403, 401):
            note = 'anti-bot (verify_paper)'
        elif e.code == 404:
            note = 'DEAD-404'
    except Exception as e:
        status = 'ERR'
        note = type(e).__name__ + ':' + str(e)[:60]
    print('%s | %-26s | %s' % (status, note[:26], u))
    time.sleep(0.4)
