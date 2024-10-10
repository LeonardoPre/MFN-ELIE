FROM python:3.10.14-bullseye
WORKDIR /app
RUN mkdir /app/label_processing
COPY ../../label_processing/text_recognition.py /app/label_processing/text_recognition.py
COPY ../../scripts/processing/tesseract.py /app/tesseract.py
RUN apt-get update
RUN yes | apt-get install tesseract-ocr
RUN yes | apt install libtesseract-dev
RUN yes | apt-get install python3-opencv
