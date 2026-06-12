FROM python:3.14-slim

WORKDIR /app

COPY requirements.txt .
RUN python -m pip install --upgrade pip && pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["pytest", "--html=reports/report.html", "--self-contained-html"]
