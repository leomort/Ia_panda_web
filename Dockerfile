FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN playwright install --with-deps

COPY . .

RUN chmod +x start.sh

ENV PORT 5000
CMD ["python", "main_whatsappweb.py"]

