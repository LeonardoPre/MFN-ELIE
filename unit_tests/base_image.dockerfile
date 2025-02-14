FROM python:3.11

WORKDIR /app

RUN apt-get update && apt-get install -y \
    python3-opencv \
    tesseract-ocr \
    libtesseract-dev