# Import third-party libraries
import re
import jiwer
from nltk import word_tokenize
import argparse
import time

# Import the necessary module from the 'label_processing' and 'label_postprocessing' module packages
from label_postprocessing.vocabulary import extract_vocabulary
from label_processing.utils import load_json, dump_json, read_vocabulary


def get_popular_words(vocabulary: dict, most_frequent: int) -> list[str]:
    """
    Extract the first `most_frequent` words with the highest occurrence from a vocabulary.

    Args:
        vocabulary (dict): A dictionary containing word frequencies.
        most_frequent (int): Number of most frequent words to extract.

    Returns:
        list[str]: List of the most frequent words.
    """
    return list(vocabulary.keys())[:most_frequent]

def fix_spelling(labels: list[dict], vocabulary: dict, most_frequent: int, threshold: float) -> list[dict]:
    """
    Fix spelling errors in transcripts based on a vocabulary.

    Args:
        labels (list[dict]): List of transcript labels.
        vocabulary (dict): Dictionary containing word frequencies for spelling suggestions.
        most_frequent (int): Number of most frequent words to consider for corrections.
        threshold (float): Character error rate (CER) threshold to apply corrections.

    Returns:
        list[dict]: List of corrected transcript labels.
    """
    fixed_labels = []
    popular_words = get_popular_words(vocabulary, most_frequent)
    
    for label in labels:
        try:
            text = label.get("text", "")
            tokens = word_tokenize(text)
            for token in tokens:
                if token.lower() in vocabulary and vocabulary[token.lower()] <= 2:
                    for word in popular_words:
                        cer = jiwer.cer(token.lower(), word)
                        if 0 < cer < threshold:
                            text = re.sub(rf'\b{re.escape(token)}\b', word, text)
            fixed_labels.append({"ID": label.get("ID", "Unknown"), "text": text})
        except Exception as e:
            print(f"Error processing label {label.get('ID', 'Unknown')}: {e}")
    
    return fixed_labels

def main():
    """
    Main function to execute the spelling correction process.
    """
    start_time = time.time()
    parser = argparse.ArgumentParser(description="Fix spelling errors in transcripts.")
    parser.add_argument("--transcripts", type=str, required=True, help="Path to the JSON file containing transcripts.")
    parser.add_argument("--freq", type=int, required=True, help="Number of most frequent words to consider.")
    parser.add_argument("--dist", type=float, required=True, help="Character error rate threshold for corrections.")
    parser.add_argument("--voc", type=str, help="Optional path to an existing vocabulary JSON file.")
    args = parser.parse_args()
    
    try:
        vocabulary = read_vocabulary(args.voc) if args.voc else extract_vocabulary(args.transcripts)
        labels = load_json(args.transcripts)
        fixed_labels = fix_spelling(labels, vocabulary, args.freq, args.dist)
        dump_json(fixed_labels, "spell_checked_transcripts.json")
        print("Saved corrected transcripts in spell_checked_transcripts.json")
    except Exception as e:
        print(f"Error: {e}")
    
    print(f"Finished in {round(time.perf_counter() - start_time, 2)} seconds")

if __name__ == "__main__":
    main()
