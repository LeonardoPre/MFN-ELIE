# Import third-parties libraries
from flask import Flask, request, jsonify, Response
from flask_cors import CORS
import os
import subprocess
import time

# Initialise Flask application
app = Flask(__name__)
CORS(app)  # Enable Cross-Origin Resource Sharing (Frontend-Backend Communication)

# Define absolute paths to pipeline scripts
PIPELINE1_SCRIPT = os.path.abspath("pipeline1.sh")
PIPELINE2_SCRIPT = os.path.abspath("pipeline2.sh")

def get_valid_files(directory):
    """Return a list of valid files in the given directory."""
    try:
        if not os.path.exists(directory):
            print(f"🚨 ERROR: Directory does NOT exist: {directory}")
            return []
        
        all_files = os.listdir(directory)
        # Filter out hidden files like .DS_Store and files starting with ._ (specific to MacOS)
        valid_files = [f for f in all_files if os.path.isfile(os.path.join(directory, f)) and not f.startswith((".", "._"))]
        return valid_files
    except Exception as e:
        print(f"🚨 ERROR: Cannot access {directory}: {e}")
        return []

@app.route("/count_files", methods=["POST"])
def count_files_endpoint():
    """API endpoint to count valid files in a specified directory."""
    data = request.json
    folder_path = data.get("folder_path")

    if not folder_path or not os.path.exists(folder_path):
        return jsonify({"🚨 ERROR": "Invalid folder path"}), 400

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
        return jsonify({"🚨 ERROR": "Invalid or missing input folder"}), 400

    # Determine which pipeline script to run
    script = PIPELINE1_SCRIPT if pipeline_number == 1 else PIPELINE2_SCRIPT

    return stream_pipeline(script, input_dir, output_dir)

def stream_pipeline(script_name, input_dir, output_dir):
    """Execute the pipeline script and stream its real-time output."""
    def generate():
        time.sleep(1)  # Small delay before execution starts

        os.makedirs(output_dir, exist_ok=True)  # Ensure output directory exists

        # Ensure the script exists and is executable
        if not os.path.exists(script_name):
            yield f"❌ ERROR: Script not found: {script_name}\n\n"
            return
        if not os.access(script_name, os.X_OK):
            yield f"❌ ERROR: Script is not executable: {script_name}\n\n"
            return

        # Command to execute the pipeline script
        command = ["bash", script_name, output_dir, input_dir]
        yield f"🔹 Running command: {' '.join(command)}\n\n"

        process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

        # Stream both stdout and stderr in real-time
        while True:
            output = process.stdout.readline()
            error = process.stderr.readline()

            if not output and not error and process.poll() is not None:
                break  # Stop when the process is done

            if output:
                yield f"☞ {output.strip()}\n\n"
            if error:
                yield f"❌ {error.strip()}\n\n"

        process.wait()

        if process.returncode == 0:
            yield "✅ Pipeline completed successfully!\n\n"
        else:
            yield "❌ Pipeline encountered an error.\n\n"

    return Response(generate(), mimetype="text/event-stream")

@app.route("/", methods=["GET"])
def home():
    """Endpoint Check."""
    return jsonify({"Flask API is running!"})

if __name__ == "__main__":
    # Run Flask application on port 5001
    app.run(host="0.0.0.0", port=5001, debug=True)