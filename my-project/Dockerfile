
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    APP_PORT=8000

WORKDIR /app

RUN groupadd --system --gid 10001 app && \
    useradd --system \
      --uid 10001 \
      --gid app \
      --no-create-home \
      --shell /usr/sbin/nologin \
      appuser

COPY --chown=appuser:app app.py web_app.py ./

USER appuser

EXPOSE 8000

CMD ["python", "web_app.py"]
