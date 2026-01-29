FROM python:3.11-alpine

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

ARG app_version
ENV APP_VERSION=${app_version:-v1.0}

CMD ["gunicorn", "main:app", "--bind", "0.0.0.0:8000", "--workers", "3", "--access-logfile", "-"]