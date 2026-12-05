# -*- coding: utf-8 -*-
"""11-30 期：拟用 35 条 URL 串行实测（403 反爬另标记，不判死链）。"""
import urllib.request, urllib.error, ssl

URLS = """
https://doi.org/10.1109/tgrs.2026.3757905
https://doi.org/10.1109/jstars.2026.3757047
https://doi.org/10.1109/jstars.2026.3756564
https://doi.org/10.1109/jstars.2026.3755084
https://doi.org/10.1029/2026gl125225
https://doi.org/10.48550/arxiv.2611.28978
https://doi.org/10.1016/j.sftr.2026.102298
https://doi.org/10.5281/zenodo.24625825
https://doi.org/10.1145/3829340.3842316
https://doi.org/10.5281/zenodo.24515887
https://gcoos.org/announcing-oceansmap/
https://doi.org/10.3389/fmars.2026.1987780
https://doi.org/10.1109/tgrs.2026.3756284
https://doi.org/10.1109/tgrs.2026.3757283
https://doi.org/10.5194/essd-18-8693-2026
https://doi.org/10.1109/tgrs.2026.3756067
https://doi.org/10.1109/lgrs.2026.3754286
https://doi.org/10.5194/essd-18-8949-2026
https://doi.org/10.21203/rs.3.rs-11726025/v1
https://doi.org/10.5194/egusphere-2026-6669
https://doi.org/10.3897/biss.10.221856
https://doi.org/10.48336/d3f8-ky50
https://doi.org/10.5281/zenodo.24358383
https://news.iqilu.com/shandong/shandonggedi/20261118/5962538.shtml
https://doi.org/10.1080/17445302.2026.2768889
https://doi.org/10.17882/121533
https://doi.org/10.17895/ices.pub.35122186
https://doi.org/10.5281/zenodo.24583613
https://doi.org/10.5281/zenodo.24585567
https://marine.copernicus.eu/user-corner/product-roadmap/transition-information?text=ARCTIC_ANALYSISFORECAST_PHY_002_001
https://github.com/mercator-ocean/copernicus-marine-toolbox/releases/tag/v2.5.2
https://doi.org/10.5281/zenodo.24527380
https://doi.org/10.5281/zenodo.20427060
https://doi.org/10.48550/arxiv.2611.34925
https://doi.org/10.5281/zenodo.24573071
""".split()

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
n_ok = n_anti = n_bad = 0
for u in URLS:
    try:
        req = urllib.request.Request(u, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) ocean-daily/1.0'})
        with urllib.request.urlopen(req, timeout=18, context=ctx) as r:
            body = r.read(4000).decode('utf-8', 'ignore')
            code = r.status
            final = r.geturl()
            tomb = 'tombstone' in body.lower() or 'gone' in body.lower()[:600]
            if tomb:
                print('TOMBSTONE | %s' % u)
                n_bad += 1
            else:
                print('%s | live | %s' % (code, u))
                n_ok += 1
    except urllib.error.HTTPError as e:
        if e.code in (403, 401, 429, 503):
            print('HTTP%d | anti-bot (verify_paper) | %s' % (e.code, u))
            n_anti += 1
        else:
            print('HTTP%d | CHECK | %s' % (e.code, u))
            n_bad += 1
    except Exception as e:
        print('ERR | %s | %s' % (str(e)[:48], u))
        n_bad += 1
print('SUMMARY OK=%d ANTI=%d BAD=%d TOTAL=%d' % (n_ok, n_anti, n_bad, len(URLS)))
