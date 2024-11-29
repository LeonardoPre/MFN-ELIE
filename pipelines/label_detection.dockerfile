FROM python:3.10.14-bullseye
WORKDIR /app
RUN mkdir /app/label_processing
COPY ./label_processing/utils.py /app/label_processing/utils.py

COPY ./label_processing/label_detection_module.py /app/label_processing/label_detection_module.py
COPY ./scripts/processing/detection.py /app/detection.py
COPY ./pipelines/requirements/detection.txt /app/detection.txt
RUN pip install -r detection.txt
RUN yes | apt-get install python3-opencv
