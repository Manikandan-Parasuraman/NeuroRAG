import json
import urllib.request

url = 'http://127.0.0.1:8000/query'
data = json.dumps({'question': 'Hello'}).encode('utf-8')
req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
try:
    with urllib.request.urlopen(req, timeout=10) as resp:
        body = resp.read().decode('utf-8')
        print('STATUS', resp.status)
        print('BODY', body)
except Exception as e:
    print('ERROR', repr(e))
    import sys
    if hasattr(e, 'read'):
        try:
            print('ERRBODY', e.read().decode('utf-8'))
        except Exception:
            pass
    sys.exit(1)
