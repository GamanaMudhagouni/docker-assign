FROM python:3.9-slim

WORKDIR /home

COPY scripts.py /home/
COPY data /home/data

RUN mkdir -p /home/data/output

CMD ["python", "scripts.py"]