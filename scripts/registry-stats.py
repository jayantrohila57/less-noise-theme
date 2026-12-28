#!/usr/bin/env python3
"""Fetch public registry metrics separately. Never invent data on request failure."""
import json
import urllib.request
from datetime import datetime, timezone

def request(url, body=None, headers=None):
    query = urllib.request.Request(url, data=body, headers=headers or {})
    with urllib.request.urlopen(query, timeout=30) as response:
        return json.load(response)

def count(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or value < 0 or int(value) != value:
        raise ValueError("Invalid registry count")
    return int(value)

marketplace_url = 'https://marketplace.visualstudio.com/_apis/public/gallery/extensionquery'
openvsx_url = 'https://open-vsx.org/api/jayantrohila/codethread-black/latest'
body = json.dumps({"filters": [{"criteria": [{"filterType": 7, "value": "JayantRohila.codethread-black"}]}], "flags": 256}).encode()
marketplace = request(marketplace_url, body, {'Content-Type': 'application/json', 'Accept': 'application/json;api-version=7.2-preview.1'})
extension = next(item for item in marketplace['results'][0]['extensions'] if item['extensionName'] == 'codethread-black' and item['publisher']['publisherName'].lower() == 'jayantrohila')
stats = {item['statisticName']: item['value'] for item in extension['statistics']}
openvsx = request(openvsx_url)
if openvsx['namespace'] != 'jayantrohila' or openvsx['name'] != 'codethread-black':
    raise ValueError('Unexpected Open VSX extension')
print(json.dumps({'checked_at': datetime.now(timezone.utc).isoformat(), 'marketplace': {'installs': count(stats['install']), 'source': marketplace_url}, 'open_vsx': {'downloads': count(openvsx['downloadCount']), 'version': openvsx['version'], 'source': openvsx_url}}, indent=2))
