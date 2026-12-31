import json, collections, re, glob
rows = json.load(open('/tmp/claude-1000/s/551374223957/scratchpad/sweep2.json'))
print(len(rows), 'total'); print(collections.Counter(r['pipe'] for r in rows).most_common(12))
TEXT = {'text-generation', 'image-text-to-text', 'any-to-any', 'text2text-generation', 'question-answering', 'conversational', 'audio-text-to-text', 'video-text-to-text', None}
rows = [r for r in rows if r['pipe'] in TEXT and r['n']]
bad = ('gguf', 'mlx', 'exl2', 'exl3', 'onnx', 'openvino')
def quant(r):
    t = r['tags']
    return any(x in t for x in bad) or any(':quantized:' in x or ':merge:' in x or ':adapter:' in x for x in t) or 'mergekit' in t or 'merge' in t or 'lora' in t or 'peft' in t
rows = [r for r in rows if not quant(r)]
print(len(rows), 'text-like, not quantised/merge/adapter')
# fingerprint: exact parameter count; earliest upload is the presumptive root
by = collections.defaultdict(list)
for r in rows: by[r['n']].append(r)
roots = []
for n, rs in by.items():
    rs.sort(key=lambda r: r['created']); root = dict(rs[0]); root['siblings'] = len(rs); root['dl_all'] = sum(x['dl'] or 0 for x in rs)
    root['orgs'] = collections.Counter(x['id'].split('/')[0] for x in rs).most_common(3)
    roots.append(root)
print(len(roots), 'distinct parameter counts')
SEVEN_ORG = {'qwen', 'google', 'ibm-granite', 'mistralai', 'llm-jp', 'zai-org', 'thudm', 'nvidia', 'alibaba-nlp', 'unsloth', 'mistral-community'}
SEVEN_ARCH = re.compile(r'qwen|gemma|granite|mistral|pixtral|nemotron|glm|chatglm|llm.?jp', re.I)
def foreign_base(r):
    org = r['id'].split('/')[0].lower()
    return [t.split(':')[-1] for t in r['tags'] if t.startswith('base_model:') and t.split(':')[-1].split('/')[0].lower() != org]
keep = []
why = collections.Counter()
for r in roots:
    org = r['id'].split('/')[0].lower(); a = ' '.join(r['arch'] or []) + ' ' + str(r['mt'])
    if org in SEVEN_ORG: why['seven org'] += 1; continue
    if SEVEN_ARCH.search(a): why['seven arch'] += 1; continue
    fb = foreign_base(r)
    if fb: why['foreign base tag'] += 1; continue
    if SEVEN_ARCH.search(r['id'].split('/')[1]): why['seven name'] += 1; continue
    keep.append(r)
print(why, len(keep), 'kept')
json.dump(keep, open('/tmp/claude-1000/s/551374223957/scratchpad/roots.json', 'w'))
print(collections.Counter((' '.join(r['arch'] or ['None'])) for r in keep).most_common(40))
for th in (0, 1, 5, 10, 25, 50): print('likes>=', th, sum(1 for r in keep if (r['likes'] or 0) >= th), '| dl_all>=500 or likes>=', th, sum(1 for r in keep if (r['likes'] or 0) >= th or r['dl_all'] >= 500))
