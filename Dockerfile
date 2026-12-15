FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN useradd -m portfolio \
    && mkdir -p /data/media \
    && chown -R portfolio:portfolio /app /data

USER portfolio

ENV DB_PATH=/data/db.sqlite3
ENV MEDIA_ROOT=/data/media

EXPOSE 8000

CMD ["sh", "-c", "python manage.py migrate && python manage.py collectstatic --noinput && gunicorn app.wsgi:application --bind 0.0.0.0:8000"]
