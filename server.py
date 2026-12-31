import functools, http.server, os
here = os.path.dirname(os.path.abspath(__file__))
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=here)
print("Open http://localhost:8000")
http.server.ThreadingHTTPServer(("127.0.0.1", 8000), handler).serve_forever()
