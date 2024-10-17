# Import third-party libraries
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

# Suppress warning messages during execution
warnings.filterwarnings('ignore')

class EmptyReferenceError(Exception):
    def __init__(self, message=None):
        self.message = message
        super().__init__(message)


def get_predicted_transcriptions(filename: str) -> str:
    """
    Loads predictions from the OCR outputs as a json file.

    Args:
        filename (str): path to the json file

    Returns:
        transcriptions (str): loaded json file
    """
    with open(filename) as f:
        transcriptions = json.load(f)
    return transcriptions


def get_gold_transcriptions(filename: str) -> dict:
    """
    Loads predictions from the groundtruth transcriptions as a csv file.

    Args:
        filename (str): path to the groundtruth csv

    Returns:
        gold_transcriptions (dict): dictionary of the form {'ID': text}
    """
    gold_transcriptions = {}
    with open(filename, encoding='utf-8-sig') as file_in:
        next(file_in)  # Skip header
        for line_number, line in enumerate(file_in, start=2):  # Start at line 2 since we skip the header
            line = line.strip()
            line_content = line.split(';')
            
            # Log the content of the line for debugging purposes
            print(f"Processing line {line_number}: {line_content}")
            
            # Ensure there are at least two elements
            if len(line_content) >= 2 and line_content[0]:
                gold_transcriptions[line_content[0]] = line_content[1]
            else:
                # Log more detailed information about problematic lines
                print(f"Warning: Skipping malformed or empty line at line {line_number}: {line_content}")
    
    return gold_transcriptions


def calculate_scores(gold_text: str, predicted_text: str) -> tuple:
    """
    Calculates CER and WER by comparing the predicted and groundtruth transcriptions.

    Args:
        gold_text (str): groundtruth transcription as a string
        predicted_text (str): predicted transcription as a string

    Returns:
        wer, cer (tuple): tuple of the two scores/None
    """
    gold_text = gold_text.lower()
    if gold_text.isspace() or len(gold_text) ==0:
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


def compare_transcriptions(gold_transcriptions: dict, predicted_transcriptions: list, output_file: str) -> tuple:
    """
    Compares the transcriptions between the ground truth (CSV) and predicted OCR outputs (JSON),
    and calculates the Word Error Rate (WER) and Character Error Rate (CER) for the common IDs.

    Args:
        gold_transcriptions (dict): A dictionary containing the ground truth transcriptions 
                                    with the form {'ID': 'text'} loaded from the CSV file.
        predicted_transcriptions (list): A list of dictionaries, where each dictionary represents 
                                         a predicted transcription with the form {'ID': 'text'} from the JSON file.
        output_file (str): The file path where the CSV output of ID, Gold, Predicted, WER, and CER will be saved.

    Returns:
        tuple: A tuple containing two lists:
               - all_wers: List of Word Error Rates (WER) for each compared transcription.
               - all_cers: List of Character Error Rates (CER) for each compared transcription.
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


def create_plot(data: list, score_name: str, file_name: str) -> None:
    """
    Create enhanced violin plot for the CER and WER scores with summary statistics.

    Args:
        data (list): List of scores (CERs or WERs).
        score_name (str): Name of the score ('CERs' or 'WERs').
        file_name (str): File path to save the plot.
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
    plt.title(f"Distribution of {score_name} for USNM_CURC_CAM", fontsize=16)
    plt.xlabel(f"{score_name}", fontsize=14)
    plt.ylabel("Density", fontsize=14)
    
    # Add legend for mean and median
    plt.legend()

    # Save the plot
    plt.savefig(file_name, dpi=300)  # Save with high resolution (300 DPI)
    plt.close()
    
    print(f"Plot saved as {file_name}")


def evaluate_text_predictions(ground_truth_file: str, predictions_file: str, out_dir: str) -> tuple:
    """
    Evaluates OCR predictions.

    Args:
        ground_truth_file (str): path to groundtruth data as a CSV
        predictions_file (str): path to OCR output as a json file

    Returns:
        wers, cers (tuple): tuple of two lists with scores
    """
    ground_truth = get_gold_transcriptions(ground_truth_file)
    generated_transcriptions = get_predicted_transcriptions(predictions_file)
    
    # Compare only common data between CSV and JSON
    wers, cers = compare_transcriptions(ground_truth, generated_transcriptions, f"{out_dir}/ocr_evaluation.csv")
    
    print(f"Mean CER: {round(np.mean(cers), 2)}, Mean WER: {round(np.mean(wers), 2)}")
    create_plot(cers, "CERs", f"{out_dir}/cers.png")
    create_plot(wers, "WERs", f"{out_dir}/wers.png")
    
    return


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--gt", type=str)
    parser.add_argument("--pred", type=str)
    parser.add_argument("--folder", nargs='?', default="result")
    args = parser.parse_args()
    evaluate_text_predictions(args.gt, args.pred, args.folder)
