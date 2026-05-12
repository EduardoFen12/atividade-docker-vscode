FROM ubuntu:24.04

RUN apt-get update && \
    apt-get install -y python3 python3-pip sqlite3 && \
    apt-get clean

WORKDIR /workspace/app

COPY app/requirements.txt .

RUN pip3 install --no-cache-dir -r requirements.txt

COPY app .

EXPOSE 5000

CMD ["python3", "app.py"]