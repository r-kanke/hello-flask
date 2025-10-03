# できるだけ軽量で、かつ本番運用にも耐えるベース
FROM python:3.12-slim AS base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

# セキュリティとサイズのために最低限のOSパッケージ
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates \
  && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# 先にrequirementsのみコピーしてレイヤキャッシュを効かせる
COPY requirements.txt /app/
RUN pip install -r requirements.txt

# アプリ本体
COPY . /app/

# 非rootユーザで実行
RUN useradd -m appuser && chown -R appuser /app
USER appuser

EXPOSE 8000

# gunicornで起動（ワーカー数はCPUコアに応じて調整推奨）
CMD ["gunicorn", "-w", "2", "-b", "0.0.0.0:8000", "app:app"]
