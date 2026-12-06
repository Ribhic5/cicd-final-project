import json
import sys
import time
from urllib.request import urlopen

base = sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:8080'
for attempt in range(30):
    try:
        with urlopen(base + '/', timeout=5) as response:
            assert response.status == 200
            assert json.load(response)['application'] == 'CI/CD Pipeline Demo'
        with urlopen(base + '/health', timeout=5) as response:
            assert response.status == 200
            result = json.load(response)
            assert result == {'status': 'ok', 'database': 'connected', 'write_read': True}
        print('PASS: application HTTP response and MongoDB write/read:', result)
        sys.exit(0)
    except Exception as error:
        print(f'Attempt {attempt + 1}/30: {error}', flush=True)
        time.sleep(2)
sys.exit('FAIL: application verification did not succeed')
