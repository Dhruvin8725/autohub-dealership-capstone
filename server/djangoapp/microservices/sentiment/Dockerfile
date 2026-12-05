FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY vader_lexicon.zip .

EXPOSE 5050

CMD ["python", "app.py"]
