FROM python:3.10.14-bullseye
WORKDIR /app
COPY . /app
RUN apt-get update
RUN yes | apt-get install tesseract-ocr
RUN yes | apt install libtesseract-dev
RUN yes | apt-get install python3-opencv
RUN pip3 install .

CMD ["./pipeline.sh", "unit_tests/testdata/output/from_docker", "unit_tests/testdata/cropped_pictures"]
