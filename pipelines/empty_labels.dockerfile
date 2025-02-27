FROM python:3.10.14-bullseye
WORKDIR /app
RUN mkdir /app/label_processing
COPY ./label_processing/utils.py /app/label_processing/utils.py


COPY ./label_processing/detect_empty_labels.py /app/label_processing/detect_empty_labels.py
COPY ./scripts/processing/analysis.py /app/detection.py
RUN pip install pillow
