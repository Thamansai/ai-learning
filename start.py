"""Launch Neuron on loopback. Only the mentor routes call Ollama."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json, webbrowser, sys, http.client

ROOT = Path(__file__).resolve().parent
HOST = '127.0.0.1:8136'
URL = 'http://' + HOST

class Neuron(BaseHTTPRequestHandler):
    def reply(self, status, data, content_type='application/json'):
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(data)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Frame-Options', 'DENY')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.headers.get('Host') != HOST or self.path not in ('/', '/Neuron6.html'):
            return self.reply(404, b'{}')
        self.reply(200, (ROOT/'Neuron6.html').read_bytes(), 'text/html; charset=utf-8')

    def do_POST(self):
        if (self.headers.get('Origin') != URL or self.headers.get('Host') != HOST
            or self.headers.get('Content-Type') != 'application/json'
            or self.path not in ('/mentor/models', '/mentor/chat')):
            return self.reply(403, b'{}')
        client = http.client.HTTPConnection('127.0.0.1', 11434, timeout=115)
        try:
            size = int(self.headers.get('Content-Length','0'))
            if not 0 < size <= 60000:
                return self.reply(413, b'{}')
            payload = json.loads(self.rfile.read(size))
            client.request('GET','/api/tags')
            tags = json.loads(client.getresponse().read(1000000))
            models = [m['name'] for m in tags['models'] if not m.get('remote_host') and 'cloud' not in m['name']]
            if self.path == '/mentor/models':
                return self.reply(200,json.dumps({'models':[{'name':n} for n in models]}).encode())
            if payload.get('model') not in models:
                return self.reply(400,b'{}')
            request = {'model':payload['model'],'prompt':str(payload['prompt'])[:14000],
                       'options':{'num_predict':700},'stream':False}
            client.request('POST','/api/generate',json.dumps(request),{'Content-Type':'application/json'})
            response=client.getresponse()
            self.reply(response.status,response.read(1000000))
        except (OSError,ValueError,KeyError,TypeError,http.client.HTTPException):
            self.reply(503,b'{}')
        finally:
            client.close()

if __name__ == '__main__':
    with ThreadingHTTPServer(('127.0.0.1',8136),Neuron) as server:
        print('Neuron is running at',URL,'- press Ctrl+C to close.',flush=True)
        if '--no-browser' not in sys.argv:
            webbrowser.open(URL+'/')
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
