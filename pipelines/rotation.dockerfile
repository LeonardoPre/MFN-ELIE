FROM python:3.10.14-bullseye
WORKDIR /app
RUN mkdir /app/label_processing
COPY ./label_processing/utils.py /app/label_processing/utils.py

COPY ./label_processing/label_rotation_module.py /app/label_processing/label_rotation_module.py
COPY ./scripts/processing/rotation.py /app/rotation.py
COPY ./pipelines/requirements/rotation.txt /app/rotation.txt
RUN pip install -r rotation.txt
RUN yes | apt-get install python3-opencv
COPY models/rotation_model.h5 /app/rotation_model.h5