import argparse
import socketserver
import sys
from flask import Flask, render_template_string, request, send_from_directory, abort
import os

#!/usr/bin/env python3
"""
Starter app for C:/Users/STUDENT/Desktop/GEN AI/myenv/app.py

Usage:
    python app.py --serve --port 8000   # start a simple HTTP file server
    python app.py --echo "hello"       # print a message
"""

import http.server

def run_server(port: int):
        handler = http.server.SimpleHTTPRequestHandler
        with socketserver.TCPServer(("", port), handler) as httpd:
                print(f"Serving HTTP on 0.0.0.0:{port} (Ctrl-C to stop)")
                try:
                        httpd.serve_forever()
                except KeyboardInterrupt:
                        print("\nServer stopped")

def echo(msg: str):
        print(msg)

def main(argv=None) -> int:
        parser = argparse.ArgumentParser(description="Minimal starter app")
        parser.add_argument("--serve", action="store_true", help="Start a simple HTTP file server")
        parser.add_argument("--port", type=int, default=8000, help="Port for --serve")
        parser.add_argument("--echo", type=str, help="Print a message and exit")
        args = parser.parse_args(argv)

        if args.echo:
                echo(args.echo)
                return 0
        if args.serve:
                run_server(args.port)
                return 0

        parser.print_help()
        return 1

if __name__ == "__main__":
        raise SystemExit(main())
        # Basic Flask UI for the starter app (exposed as `app` for the flask CLI)

        app = Flask(__name__)

        _INDEX_HTML = """<!doctype html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>Minimal Flask UI</title>
            <style>
                body{font-family:Arial,Helvetica,sans-serif;margin:2rem auto;max-width:900px}
                header{display:flex;justify-content:space-between;align-items:center}
                form input{padding:.4rem;margin-right:.4rem;width:60%}
                ul{list-style:none;padding-left:0}
                li{margin:.2rem 0}
                a{color:#0074D9;text-decoration:none}
            </style>
        </head>
        <body>
            <header>
                <h1>Minimal Flask UI</h1>
                <small>cwd: {{ cwd }}</small>
            </header>

            <section>
                <h2>Echo</h2>
                <form action="{{ url_for('echo_ui') }}" method="post">
                    <input name="message" placeholder="Type a message" value="{{ message|default('') }}">
                    <button type="submit">Echo</button>
                </form>
                {% if message %}
                    <p><strong>Echoed:</strong> {{ message }}</p>
                {% endif %}
            </section>

            <section>
                <h2>Files</h2>
                <ul>
                    {% for f in files %}
                        <li><a href="{{ url_for('serve_file', filename=f) }}">{{ f }}</a></li>
                    {% else %}
                        <li>(no files)</li>
                    {% endfor %}
                </ul>
            </section>
        </body>
        </html>
        """

        @app.route("/", methods=["GET"])
        def index():
                files = sorted(os.listdir("."))
                return render_template_string(_INDEX_HTML, files=files, cwd=os.path.abspath("."))

        @app.route("/echo", methods=["POST"])
        def echo_ui():
                msg = request.form.get("message", "")
                files = sorted(os.listdir("."))
                return render_template_string(_INDEX_HTML, message=msg, files=files, cwd=os.path.abspath("."))

        @app.route("/files/<path:filename>")
        def serve_file(filename):
                safe_root = os.path.abspath(".")
                target = os.path.abspath(os.path.join(safe_root, filename))
                # prevent escaping the cwd
                if not target.startswith(safe_root) or not os.path.exists(target):
                        abort(404)
                return send_from_directory(safe_root, filename)