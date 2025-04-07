from flask import Flask, request, jsonify, Response
from flask_cors import CORS
import os
import subprocess
import time
import shlex

# Initialise Flask application
app = Flask(__name__)
CORS(app)

# Define absolute paths to pipeline scripts
PIPELINE1_SCRIPT = os.path.abspath("pipeline1.sh")
PIPELINE2_SCRIPT = os.path.abspath("pipeline2.sh")

def get_valid_files(directory):
    """Return a list of valid files in the given directory."""
    try:
        directory = os.path.abspath(directory)
        if not os.path.exists(directory):
            print(f"\n🚨 ERROR: Directory does NOT exist: {directory}\n")
            return []
        
        all_files = os.listdir(directory)
        valid_files = [f for f in all_files if os.path.isfile(os.path.join(directory, f)) and not f.startswith((".", "._"))]
        return valid_files
    except Exception as e:
        print(f"\n🚨 ERROR: Cannot access {directory}: {e}\n")
        return []

@app.route("/count_files", methods=["POST"])
def count_files_endpoint():
    """API endpoint to count valid files in a specified directory."""
    data = request.json
    folder_path = data.get("folder_path")

    if not folder_path or not os.path.exists(folder_path):
        return jsonify({"error": "Invalid folder path"}), 400

    file_count = len(get_valid_files(folder_path))
    return jsonify({"file_count": file_count})

@app.route("/run_pipeline", methods=["POST"])
def run_pipeline():
    """API endpoint to execute a pipeline script and stream real-time output."""
    data = request.json
    pipeline_number = data.get("pipeline")
    input_dir = data.get("input_dir")
    output_dir = data.get("output_dir")

    if not input_dir or not os.path.exists(input_dir):
        return jsonify({"error": "Invalid or missing input folder"}), 400

    script = PIPELINE1_SCRIPT if pipeline_number == 1 else PIPELINE2_SCRIPT
    return stream_pipeline(script, input_dir, output_dir)

def stream_pipeline(script_name, input_dir, output_dir):
    """Execute the pipeline script and stream its real-time output step by step."""
    def generate():
        time.sleep(1)
        os.makedirs(output_dir, exist_ok=True)

        if not os.path.exists(script_name):
            yield "\n❌ ERROR: Script not found: {script_name}\n\n"
            return
        if not os.access(script_name, os.X_OK):
            yield "\n❌ ERROR: Script is not executable: {script_name}\n\n"
            return

        command = ["bash", script_name, output_dir, input_dir]
        #yield f"\n🔹 Running command: {shlex.join(command)}\n\n"

        process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

        while True:
            output = process.stdout.readline().strip()
            error = process.stderr.readline().strip()

            if not output and not error and process.poll() is not None:
                break

            if output:
                steps = output.split("☞")
                for step in steps:
                    step_clean = step.strip()
                    if step_clean and not step_clean.startswith("Postprocessed JSON"):
                        yield f"\n☞ {step_clean}\n\n"

            if error:
                yield f"\n❌ {error}\n\n"

        process.wait()
        ''''
        yield "\n\n"

        if process.returncode == 0:
            yield "\n✅ Pipeline completed successfully!\n\n"
        else:
            yield "\n❌ Pipeline encountered an error.\n\n"
        '''
    return Response(generate(), mimetype="text/event-stream")

@app.route("/", methods=["GET"])
def home():
    """Endpoint Check."""
    return jsonify({"message": "Flask API is running!"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
# Define absolute paths to pipeline scripts
PIPELINE1_SCRIPT = os.path.abspath("pipeline1.sh")
PIPELINE2_SCRIPT = os.path.abspath("pipeline2.sh")

def get_valid_files(directory):
    """Return a list of valid files in the given directory."""
    try:
        directory = os.path.abspath(directory)
        if not os.path.exists(directory):
            print(f"\n🚨 ERROR: Directory does NOT exist: {directory}\n")
            return []
        
        all_files = os.listdir(directory)
        valid_files = [f for f in all_files if os.path.isfile(os.path.join(directory, f)) and not f.startswith((".", "._"))]
        return valid_files
    except Exception as e:
        print(f"\n🚨 ERROR: Cannot access {directory}: {e}\n")
        return []

@app.route("/count_files", methods=["POST"])
def count_files_endpoint():
    """API endpoint to count valid files in a specified directory."""
    data = request.json
    folder_path = data.get("folder_path")

    if not folder_path or not os.path.exists(folder_path):
        return jsonify({"error": "Invalid folder path"}), 400

    file_count = len(get_valid_files(folder_path))
    return jsonify({"file_count": file_count})

@app.route("/run_pipeline", methods=["POST"])
def run_pipeline():
    """API endpoint to execute a pipeline script and stream real-time output."""
    data = request.json
    pipeline_number = data.get("pipeline")
    input_dir = data.get("input_dir")
    output_dir = data.get("output_dir")

    if not input_dir or not os.path.exists(input_dir):
        return jsonify({"error": "Invalid or missing input folder"}), 400

    script = PIPELINE1_SCRIPT if pipeline_number == 1 else PIPELINE2_SCRIPT
    return stream_pipeline(script, input_dir, output_dir)

def stream_pipeline(script_name, input_dir, output_dir):
    """Execute the pipeline script and stream its real-time output step by step."""
    def generate():
        time.sleep(1)
        os.makedirs(output_dir, exist_ok=True)

        if not os.path.exists(script_name):
            yield "\n❌ ERROR: Script not found: {script_name}\n\n"
            return
        if not os.access(script_name, os.X_OK):
            yield "\n❌ ERROR: Script is not executable: {script_name}\n\n"
            return

        command = ["bash", script_name, output_dir, input_dir]
        #yield f"\n🔹 Running command: {shlex.join(command)}\n\n"

        process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

        while True:
            output = process.stdout.readline().strip()
            error = process.stderr.readline().strip()

            if not output and not error and process.poll() is not None:
                break

            if output:
                steps = output.split("☞")
                for step in steps:
                    if step.strip():
                        yield f"\n☞ {step.strip()}\n\n"

            if error:
                yield f"\n❌ {error}\n\n"

        process.wait()

        if process.returncode == 0:
            yield "\n\n✅ Pipeline completed successfully!\n\n"
        else:
            yield "\n\n❌ Pipeline encountered an error.\n\n"

    return Response(generate(), mimetype="text/event-stream")

@app.route("/", methods=["GET"])
def home():
    """Endpoint Check."""
    return jsonify({"message": "Flask API is running!"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)