import jiwer
import json
import numpy as np
import csv
from cer import calculate_cer
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import warnings
import argparse
from editdistance import eval

# Suppress warning messages during execution
warnings.filterwarnings('ignore')

# Custom exception for empty reference error
class EmptyReferenceError(Exception):
    def __init__(self, message=None):
        self.message = message
        super().__init__(message)


# Function to calculate Character Error Rate (CER)
def calculate_cer(reference: list, hypothesis: list) -> float:
    """
    Calculates the Character Error Rate (CER).
    CER = (S + D + I) / N
    where:
        S = number of substitutions
        D = number of deletions
        I = number of insertions
        N = length of the reference text

    :param reference: list of reference strings (ground truth)
    :param hypothesis: list of hypothesis strings (predicted text)
    :return: CER as a float
    """
    # Ensure we have at least one reference text
    if not reference or len(reference[0]) == 0:
        return 0.0

    # Calculate character-level edit distance
    edit_distance = eval(reference[0], hypothesis[0])

    # Get the length of the reference string
    reference_length = len(reference[0])

    # Calculate CER
    cer = edit_distance / reference_length

    return cer


# Function to load gold transcriptions from a CSV file
def get_gold_transcriptions(filename: str, sep: str = ',') -> dict:
    """
    Loads predictions from the groundtruth transcriptions as a CSV file.
    """
    gold_transcriptions = {}

    with open(filename, encoding='utf-8-sig') as file_in:
        # Use tab delimiter for CSV
        csv_reader = csv.reader(file_in, delimiter=sep)
        next(csv_reader)  # Skip header

        print("Reading CSV data...")

        # Read the rows and print a few entries to debug
        for line_number, line in enumerate(csv_reader, start=2):
            if len(line) != 2:
                print(f"Skipping malformed line {line_number}: {line}")
                continue

            # Clean up spaces
            line = [field.strip() for field in line]

            # Store transcription
            gold_transcriptions[line[0]] = line[1]
        
        print(f"Total entries in ground truth (CSV): {len(gold_transcriptions)}")

    return gold_transcriptions


# Function to load predicted transcriptions from a JSON file
def load_json_predictions(filename: str) -> list:
    """
    Loads predictions from a JSON file.
    """
    with open(filename, 'r', encoding='utf-8-sig') as f:
        predictions = json.load(f)
        
    print(f"Total entries in predictions (JSON): {len(predictions)}")
    return predictions


# Function to calculate WER and CER by comparing ground truth and predicted transcriptions
def calculate_scores(gold_text: str, predicted_text: str) -> tuple:
    """
    Calculates CER and WER by comparing the predicted and groundtruth transcriptions.
    """
    gold_text = gold_text.lower()
    if gold_text.isspace() or len(gold_text) == 0:
        raise EmptyReferenceError("The reference string is empty.")
    predicted_text = predicted_text.lower()
    if not gold_text.startswith("http") and not gold_text.startswith("MfN URI"):
        all_scores = jiwer.compute_measures(gold_text, predicted_text)
        wer = all_scores['wer']
        # Calculate normalized WER
        # wer = ((all_scores["insertions"] + all_scores["deletions"] +
        #     all_scores["substitutions"])/len(gold_text))
        # Calculate normalized CER
        cer = calculate_cer([gold_text], [predicted_text])
        wer = round(wer, 2)
        cer = round(cer, 2)
        return wer, cer
    return None


# Function to compare transcriptions from gold (CSV) and predicted (JSON)
def compare_transcriptions(gold_transcriptions: dict, predicted_transcriptions: list, output_file: str) -> tuple:
    """
    Compares the transcriptions between the ground truth (CSV) and predicted OCR outputs (JSON),
    and calculates the Word Error Rate (WER) and Character Error Rate (CER) for the common IDs.
    """
    all_wers = []
    all_cers = []

    # Normalize the keys of the gold_transcriptions dictionary (lowercase, strip spaces)
    normalized_gold_transcriptions = {k.strip().lower(): v for k, v in gold_transcriptions.items()}
    
    # Normalize the IDs in the predicted transcriptions (lowercase, strip spaces)
    predicted_ids = {entry["ID"].strip().lower() for entry in predicted_transcriptions}
    
    # Find common IDs between both sets
    common_ids = predicted_ids.intersection(normalized_gold_transcriptions.keys())

    print(f"Total IDs in ground truth (CSV): {len(normalized_gold_transcriptions)}")
    print(f"Total IDs in predictions (JSON): {len(predicted_ids)}")
    print(f"Common IDs: {len(common_ids)}")

    with open(output_file, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Gold", "Predicted", "WER", "CER"])

        # Process only common IDs found in both files
        for transcript_info in predicted_transcriptions:
            transcript_id = transcript_info["ID"].strip().lower()

            # Check if the current ID is in the common_ids set
            if transcript_id in common_ids:
                gold = normalized_gold_transcriptions[transcript_id]
                
                # Normalize predicted transcription by converting to a single line (removing newlines)
                predicted = transcript_info["text"].replace('\n', ' ').replace('\r', ' ').strip()

                try:
                    # Calculate scores (WER and CER)
                    scores = calculate_scores(gold, predicted)

                    if scores is not None:
                        all_wers.append(scores[0])
                        all_cers.append(scores[1])
                        writer.writerow([transcript_info["ID"], gold, predicted, scores[0], scores[1]])
                except EmptyReferenceError as e:
                    print(f"Skipping ID '{transcript_info['ID']}' due to empty reference: {e}")
    
    return all_wers, all_cers


# Function to create and save the plot
def create_plot(data: list, score_name: str, file_name: str) -> None:
    """
    Create enhanced violin plot for the CER and WER scores with summary statistics.
    """
    plt.figure(figsize=(10, 6))

    # Convert data into a DataFrame for easier plotting
    df = pd.DataFrame(data, columns=[score_name])

    # Create the violin plot
    sns.violinplot(data=df, inner="box", cut=1, palette="Set2")

    # Add mean and median lines
    mean_value = df[score_name].mean()
    median_value = df[score_name].median()
    
    # Plot mean and median
    plt.axhline(mean_value, color='r', linestyle='--', label=f'Mean: {mean_value:.2f}')
    plt.axhline(median_value, color='g', linestyle='-', label=f'Median: {median_value:.2f}')

    # Set titles and labels
    plt.title(f"Distribution of {score_name} for MfN_LEP_SEASIA", fontsize=16)
    plt.xlabel(f"{score_name}", fontsize=14)
    plt.ylabel("Density", fontsize=14)
    
    # Add legend for mean and median
    plt.legend()

    # Save the plot
    plt.savefig(file_name, dpi=300)  # Save with high resolution (300 DPI)
    plt.close()
    
    print(f"Plot saved as {file_name}")


# Main evaluation function
def evaluate_text_predictions(ground_truth_file: str, predictions_file: str, out_dir: str) -> tuple:
    """
    Evaluates OCR predictions.
    """
    ground_truth = get_gold_transcriptions(ground_truth_file)
    generated_transcriptions = load_json_predictions(predictions_file)
    
    # Compare only common data between CSV and JSON
    wers, cers = compare_transcriptions(ground_truth, generated_transcriptions, f"{out_dir}/ocr_evaluation.csv")
    
    print(f"Mean CER: {round(np.mean(cers), 2)}, Mean WER: {round(np.mean(wers), 2)}")
    create_plot(cers, "CERs", f"{out_dir}/cers.png")
    create_plot(wers, "WERs", f"{out_dir}/wers.png")
    
    return


# Main entry point for the script
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--gt", type=str, help="Path to ground truth CSV file")
    parser.add_argument("--pred", type=str, help="Path to predictions JSON file")
    parser.add_argument("--folder", nargs='?', default="result", help="Output folder to save results")
    args = parser.parse_args()

    # Call the main evaluation function
    evaluate_text_predictions(args.gt, args.pred, args.folder)