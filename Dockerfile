FROM python:3.14-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY config.py extract.py transform.py load.py load_db.py main.py ./

CMD ["python", "main.py"]