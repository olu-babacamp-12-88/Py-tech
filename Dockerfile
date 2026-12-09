FROM python:3.12-slim
WORKDIR /app
COPY benchmark benchmark
COPY tests tests
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
USER 10001:10001
CMD ["python", "-m", "unittest", "discover", "-s", "tests", "-v"]
