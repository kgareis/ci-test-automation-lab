FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN python -m pip install --no-cache-dir -r requirements.txt

COPY communication/ communication/
COPY tests/ tests/
COPY scripts/ scripts/

CMD ["python", "-m", "pytest", "tests/unit", "-v", "--junitxml=reports/unit-tests.xml", "--html=reports/unit-tests.html", "--self-contained-html"]
