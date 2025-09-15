FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --default-timeout=100 --no-cache-dir -r requirements.txt

COPY . .
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]

