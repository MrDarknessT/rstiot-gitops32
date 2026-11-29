FROM python:3.12-alpine

LABEL org.bstu.course="RSIOT" org.bstu.variant="32" org.bstu.slug="230204-v32"

ARG APP_VERSION=local
ENV APP_VERSION=${APP_VERSION} PORT=8112 PYTHONUNBUFFERED=1

WORKDIR /app
COPY main.py ./main.py

USER 10001:10001
EXPOSE 8112

CMD ["python", "main.py"]
