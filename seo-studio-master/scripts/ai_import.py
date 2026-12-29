import argparse, json, hashlib, sys
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

STATUSES = {'observed', 'inferred', 'synthetic', 'unavailable', 'not_tested', 'estimated'}
def normalize(url):
    p = urlsplit(url)
    if p.scheme not in ('http', 'https') or not p.hostname or p.username or p.password:
        raise ValueError('Citation URL must be public HTTP(S), without credentials')
    query = urlencode(sorted((k,v) for k,v in parse_qsl(p.query, keep_blank_values=True) if not k.lower().startswith('utm_')))
    return urlunsplit((p.scheme.lower(), p.netloc.lower(), p.path or '/', query, ''))
def process(data):
    if not isinstance(data, dict) or data.get('schema_version') != '1.0' or not isinstance(data.get('observations'), list):
        raise ValueError('Expected schema_version 1.0 and observations array')
    result=[]
    for row in data['observations']:
        if not isinstance(row, dict) or row.get('status') not in STATUSES or not isinstance(row.get('prompt'), str) or not row['prompt'].strip():
            raise ValueError('Each observation needs a prompt and valid status')
        if row['status'] == 'observed' and not all(isinstance(row.get(k), str) and row[k].strip() for k in ('source','observed_at')):
            raise ValueError('Observed records require source and observed_at')
        citations=row.get('citations', [])
        if not isinstance(citations, list) or not all(isinstance(x,str) for x in citations): raise ValueError('citations must be an array of URLs')
        urls=sorted(set(normalize(x) for x in citations))
        result.append({'prompt': row['prompt'], 'status': row['status'], 'source':row.get('source'), 'observed_at':row.get('observed_at'), 'citations':urls})
    return {'schema_version':'1.0','observations':result,'gate': 'PASS' if result and all(x['status']=='observed' and x['source'] and x['observed_at'] for x in result) else 'BLOCKED', 'note':'PASS checks provenance fields only; it does not verify source truth or grant publication.'}
def main():
    p=argparse.ArgumentParser(description='Offline AI research import; no network or provider credentials.')
    p.add_argument('input',type=Path); p.add_argument('--output',type=Path,required=True)
    a=p.parse_args()
    try:
        if a.input.resolve() == a.output.resolve(): raise ValueError('Input and output must differ')
        data=json.loads(a.input.read_text(encoding='utf-8')); out=process(data)
        out['input_sha256']=hashlib.sha256(a.input.read_bytes()).hexdigest()
        if a.output.exists(): raise ValueError('Output already exists; choose a new path')
        a.output.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(out['gate']); return 0 if out['gate']=='PASS' else 2
    except (ValueError,OSError,json.JSONDecodeError) as e:
        print('ERROR: '+str(e),file=sys.stderr); return 1
if __name__=='__main__': sys.exit(main())
