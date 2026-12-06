from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pymongo import MongoClient

client = MongoClient(os.getenv('MONGO_URI', 'mongodb://mongo:27017'), serverSelectionTimeoutMS=2000)

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            status, body = 200, {'application': 'CI/CD Pipeline Demo'}
        elif self.path == '/health':
            try:
                client.admin.command('ping')
                collection = client.pipeline_demo.checks
                collection.update_one({'_id': 'deployment'}, {'$set': {'verified': True}}, upsert=True)
                assert collection.find_one({'_id': 'deployment'})['verified'] is True
                status, body = 200, {'status': 'ok', 'database': 'connected', 'write_read': True}
            except Exception:
                status, body = 503, {'status': 'unavailable'}
        else:
            status, body = 404, {'status': 'not found'}
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

if __name__ == '__main__':
    ThreadingHTTPServer(('0.0.0.0', 8080), Handler).serve_forever()
