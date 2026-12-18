FROM docker.io/library/python:3.11-slim
WORKDIR /app

COPY calculator.py .
COPY batch_calculator.py .
COPY batch_runner.py .
COPY data ./data
COPY smoke-test ./smoke-test

CMD ["python3", "batch_runner.py", "data/normal.csv", "results.csv"]
