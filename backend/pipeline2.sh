#!/bin/bash
# Shell script to connect the components of the pipeline

set -e  # Exit immediately if a command exits with a non-zero status.
set -u  # Treat unset variables as an error when substituting.

# Usage message
if [ "$1" == "-h" ]; then
  echo "Usage:"
  echo "$0 <output dir> <dirname cropped files>"
  exit 0
fi

# Validate input arguments
if [ "$#" -lt 2 ]; then
  echo "Error: Missing arguments."
  echo "Usage: $0 <output dir> <dirname cropped files>"
  exit 1
fi

# Ensure Python is installed
check_command() {
  command -v python3 >/dev/null 2>&1 || { echo "Error: Python3 not found"; exit 1; }
}

check_command  # Ensure Python is available

# Set up directories
output_dir="$1"
mkdir -p "$output_dir"
outlog="${output_dir}/out.log"
errlog="${output_dir}/err.log"
echo "Pipeline started at $(date)" > "$outlog"
echo "Errors" > "$errlog"

script_dir="$(cd "$(dirname "$0")/../scripts/processing" && pwd)"
script_dir_post="$(cd "$(dirname "$0")/../scripts/postprocessing" && pwd)"

# Ensure the script directory exists
if [ ! -d "$script_dir" ]; then
  echo "Error: The script directory '$script_dir' does not exist." >> "$errlog"
  exit 1
fi

# Function to run a command and log its output
run_command() {
  local command="$1"
  local log_file="$2"
  echo "Running: $command" >> "$log_file"
  eval "$command" >> "$log_file" 2>> "$log_file"
  if [ $? -ne 0 ]; then
    echo "Error running: $command" >> "$log_file"
    exit 1
  fi
}

# Step 1: Detection
echo "Step 1: Detection..."
cropped="${output_dir}"
run_command "python3 ${script_dir}/detection.py -j $2 -o ${cropped}" "$outlog"

# Step 2: Analysis
echo "Step 2: Analysis..."
non_empty_dir="${output_dir}/not_empty"
empty_dir="${output_dir}/empty"
input_folder_name=$(basename "$2")
cropped_folder="${output_dir}/${input_folder_name}_cropped"
run_command "python3 ${script_dir}/analysis.py -i ${cropped_folder} -o ${output_dir}" "$outlog"

# Step 3: Image classification -> identifier/not_identifier
echo "Step 3: Performing image classification -> identifier/not_identifier..."
not_nuri_dir="${output_dir}/not_identifier"
run_command "python3 ${script_dir}/classifiers.py -m 1 -o ${output_dir} -j ${non_empty_dir}" "$outlog"

# Step 4: Image classification -> handwritten/printed
echo "Step 4: Performing image classification -> handwritten/printed..."
typed_dir="${output_dir}/printed"
run_command "python3 ${script_dir}/classifiers.py -m 2 -o ${output_dir} -j ${not_nuri_dir}" "$outlog"

# Step 5: Rotate pictures
#echo "Step 5: Rotating pictures..."
#rotated_dir="${output_dir}/rotated"
#mkdir -p "$rotated_dir"
#run_command "python3 ${script_dir}/rotation.py -o ${rotated_dir} -i ${typed_dir}" "$outlog"

# Ensure images exist before proceeding to OCR
if ! ls "${typed_dir}"/*.jpg 1> /dev/null 2>&1; then
  echo "Error: No images found in ${typed_dir} for OCR." >> "$errlog"
  exit 1
fi

# Step 5: Perform OCR
echo "Step 5: Performing OCR..."
results_ocr="${output_dir}/ocr_preprocessed.json"
run_command "python3 ${script_dir}/tesseract.py -d ${typed_dir} -o ${output_dir}" "$outlog"

# Step 6: Postprocessing
echo "Step 6: Postprocessing..."
run_command "python3 ${script_dir_post}/process.py -j ${results_ocr} -o ${output_dir}" "$outlog"
postprocessed_json="$(realpath "${output_dir}/corrected_transcripts.json")"

echo "Postprocessed JSON: $postprocessed_json"
