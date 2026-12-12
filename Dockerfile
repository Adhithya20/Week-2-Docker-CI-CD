# Stage 1: Build dependencies
FROM python:3.10-slim AS builder

WORKDIR /build

COPY requirements.txt .

RUN pip install --no-cache-dir --prefix=/install -r requirements.txt


# Stage 2: Runtime image
FROM python:3.10-slim AS runtime

WORKDIR /app

COPY --from=builder /install /usr/local

COPY app/ ./app/
COPY run.py .

EXPOSE 5000

CMD ["python", "run.py"]
