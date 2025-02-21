#!/bin/bash
#shell script as a first try to connect the components of the pipeline
set -e #Exit immediately if a command exits with a non-zero status.
#set -x #Print commands and their arguments as they are executed.
set -u #Treat unset variables as an error when substituting.

if [ "$1" == "-h" ]; then
  echo "usage:"
  echo "$0 [-h] <output dir> <dirname cropped files>"
  exit 0
fi

# Check if output dir exists and if not create it
output_dir="$1"
mkdir -p "$output_dir"
outlog="${output_dir}/out.log"
echo "Logs" > "$outlog"
errlog="${output_dir}/err.log"

# Function to run a command and log its output
run_command() {
  local command="$1"
  local log_file="$2"
  $command >> "$log_file" 2>> "$log_file"
  if [ $? -ne 0 ]; then
    echo "Error running: $command" > "$log_file"
  fi
}

echo "step 1: analysis..."

non_empty_dir="${output_dir}/not_empty"
empty_dir="${output_dir}/empty"
run_command "analysis.py -i $2 -o ${output_dir}" "$outlog"


echo "step 2: rotating pictures..."
# Create a directory for rotated pictures
rotated_dir="${output_dir}/rotated"
mkdir -p "$rotated_dir"
# Actual rotation
pwd
run_command "rotation.py -o ${rotated_dir} -i ${non_empty_dir} -p models/rotation_model.h5" "$outlog"
#TODO check if pictures exists in this direcory 

echo "step 3: performing image classification -> nuri/not_nuri..."
not_nuri_dir="${output_dir}/not_identifier"

run_command "classifiers.py -m 1 -o ${output_dir} -j ${rotated_dir}" "$outlog"

echo "step 4:  performing image classification -> handwritten/printed..."
typed_dir="${output_dir}/printed"

run_command "classifiers.py -m 2 -o ${output_dir} -j ${not_nuri_dir}" "$outlog"  

echo "step 5: performing OCR and saving resulting JSON in ${results_ocr}" 
results_ocr="${output_dir}/ocr_preprocessed.json"
run_command "tesseract.py -d ${typed_dir} -o ${output_dir}" "$outlog"

echo "step 6: postprocessing..."
run_command "process.py -j ${results_ocr} -o ${output_dir}" "$outlog"
postprocessed_json="$(realpath "${output_dir}/corrected_transcripts.json")"

echo "Pipeline finished. Postprocessed JSON: $postprocessed_json"


