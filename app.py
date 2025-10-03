from __future__ import annotations
from flask import Flask, jsonify, request
import logging
import sys
import time

def create_app() -> Flask:
    app = Flask(__name__)

    # ---- ロギング（コンテナ向け：stdout へ出力、タイムスタンプ付き） ----
    handler = logging.StreamHandler(sys.stdout)
    formatter = logging.Formatter(
        fmt="%(asctime)s %(levelname)s %(name)s %(message)s",
        datefmt="%Y-%m-%dT%H:%M:%S%z",
    )
    handler.setFormatter(formatter)
    app.logger.setLevel(logging.INFO)
    app.logger.addHandler(handler)
    app.logger.propagate = False

    @app.get("/")
    def index():
        app.logger.info("hello flask!")
        return jsonify({"message": "Hello, Flask!"})

    @app.get("/healthz")
    def healthz():
        # 簡単なヘルスチェック
        app.logger.info("health check")
        return jsonify({"status": "ok", "time": time.time()})

    @app.post("/api/echo")
    def echo():
        data = request.get_json(silent=True) or {}
        app.logger.info("echo called: %s", data)
        return jsonify({"echo": data})

    return app

# gunicorn 用にモジュール変数として公開
app = create_app()

if __name__ == "__main__":
    # ローカル実行（開発用）
    app.run(host="0.0.0.0", port=8000)
