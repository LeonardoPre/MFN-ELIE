FROM python:3.10.14-bullseye
WORKDIR /app
RUN mkdir /app/label_processing

COPY ./label_processing/label_detection.py /app/label_processing/label_detection.py
COPY ./scripts/processing/detection.py /app/detection.py 
COPY ./pipelines/requirements/segmentation.txt /app/segementation.txt
RUN pip install -r rotation.txt
RUN yes | apt-get install python3-opencv
COPY models/label_detection_model.pth /app/label_detection_model.pth
