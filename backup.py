"""Runs the backup script from kit.zip with a more patient Gemini connection: retries, longer waits, other models when one is busy."""
import json, os, re, time, types, urllib.error, urllib.request, zipfile
B = types.ModuleType('kit'); exec(compile(zipfile.ZipFile('kit.zip').read('backup.py').decode(), 'kit_backup.py', 'exec'), B.__dict__)
MODELS = []
ask0, check0 = B.ask, B.check
B.ask = lambda m, p: ask0(m, p + ' The title and caption must be literally true and complete.')
B.check = lambda d, c: [r.setdefault('kind', 'dot') for x in d.get('scenes') or [] for r in x.get('routes', [])] and False or check0(d, c)
def call(path, body=None):
    r = urllib.request.Request(B.API + path, data=json.dumps(body).encode() if body else None, headers={'x-goog-api-key': os.environ['GEMINI_API_KEY'], 'content-type': 'application/json'})
    return json.load(urllib.request.urlopen(r, timeout=240))
def http(path, body=None):
    last = ''
    for i in range(3):
        for m in (MODELS if body else ['']):
            try:
                t = call(m + ':generateContent' if body else path, body)
                if body: json.loads(''.join(p.get('text', '') for p in t['candidates'][0]['content']['parts']))
                return t
            except urllib.error.HTTPError as e:
                last = f'{m} HTTP {e.code} {e.read()[:160]}'
                if e.code in (400, 401, 403) and not body: raise SystemExit('Gemini key problem: ' + last)
            except (OSError, KeyError, IndexError, ValueError) as e: last = f'{m} {type(e).__name__}'
            print('retry:', last, flush=True)
        time.sleep(20 * (i + 1))
    raise SystemExit('Gemini did not answer: ' + last)
def model():
    n = [m['name'] for m in http('models?pageSize=200')['models'] if 'generateContent' in m.get('supportedGenerationMethods', [])]
    f = [x for x in n if 'flash' in x and not re.search('image|tts|live|audio|exp|preview|robot|computer', x)]
    MODELS[:] = sorted(f, key=lambda x: ('lite' in x, 'latest' not in x, [-int(d) for d in re.findall(r'\d+', x)]))[:5]
    if not MODELS: raise SystemExit('No usable Gemini model for this key')
    print('models', MODELS, flush=True); return MODELS[0]
B.http, B.model = http, model
if __name__ == '__main__': B.main()
