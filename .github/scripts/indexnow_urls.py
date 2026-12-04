import os, sys, json, re
mode = sys.argv[1] if len(sys.argv) > 1 else 'changed'
text = sys.stdin.read()
if mode == 'sitemap':
    urls = re.findall(r'<loc>(.*?)</loc>', text)
else:
    urls = []
    for line in text.splitlines():
        f = line.strip()
        if not f or not os.path.isfile(f):
            continue
        try:
            content = open(f, encoding='utf-8', errors='ignore').read(1024)
            if 'noindex' in content.lower():
                continue
        except Exception:
            pass
        if f == 'index.html':
            urls.append('https://baripas.github.io/')
        elif f.endswith('/index.html'):
            urls.append('https://baripas.github.io/' + f[:-10])
        else:
            urls.append('https://baripas.github.io/' + f)
print(json.dumps(urls))
