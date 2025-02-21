#!/usr/bin/env python3
# Import the necessary module from the 'label_processing' module package
import label_processing.tensorflow_classifier

# Import third party libraries
import argparse
import os
import warnings
import time

# Suppress warning messages during execution
warnings.filterwarnings('ignore')


def parse_arguments() -> argparse.Namespace:
    """
    Parse command-line arguments using argparse.

    Returns:
        argparse.Namespace: Parsed command-line arguments.
    """
    usage = 'classifiers.py [-h] [-m <model number>/-p <path to model> -c <path to classes>] -j <path to jpgs> -o <path to outputs>'
    
    # Define command-line arguments and their descriptions
    parser = argparse.ArgumentParser(
        description="Execute the tensorflow_classifier.py module.",
        add_help = False,
        usage = usage)

    parser.add_argument(
            '-h','--help',
            action='help',
            help='Description of the command-line arguments.'
            )

    parser.add_argument(
        '-m', '--model',
        type=int,
        choices=range(1, 4),
        help=('Write the number of the selected classifier model:\n'
             '1: identifier or not_identifier\n'
             '2: handwritten or printed\n'
             '3: multi label image or single label image')
    )

    parser.add_argument(
        '-p', '--model_path',
        type=str,
        help=("Provide a path to the selected model file, instead of the default models.")
    )

    parser.add_argument(
        '-c', '--classes_path',
        type=str,
        help=("Provide a class names file path, that corresponds to the selected model.")
    )

    parser.add_argument(
        '-o', '--out_dir',
        type=str,
        default=os.getcwd(),
        help=('Directory to store outputs: classified pictures and CSV (default: current working directory).')
    )

    parser.add_argument(
        '-j', '--jpg_dir',
        type=str,
        required=True,
        help=('Directory where the inputs (JPEG images) are stored.')
    )

    return parser.parse_args()

def get_model_path(model_int: int) -> str:
    """
    Retrieve the path to the selected model based on the model number.
    
    Args:
        model_int (int): The selected model number.
    
    Returns:
        str: Absolute path to the selected model file.
    """
    script_dir = os.path.dirname(__file__)
    model_paths = {
        1: "../../models/label_classifier_identifier_not_identifier",
        2: "../../models/label_classifier_hp",
        3: "../../models/label_classifier_multi_single"
    }
    return os.path.abspath(os.path.join(script_dir, model_paths.get(model_int, "")))

def get_class_names(model_int: int) -> list:
    """
    Retrieve class names based on the model number.
    
    Args:
        model_int (int): The selected model number.
    
    Returns:
        list: List of class names for the selected model.
    """
    class_names = {
        1: ["not_identifier", "identifier"],
        2: ["handwritten", "printed"],
        3: ["multi", "single"]
    }
<<<<<<< HEAD
    return class_names.get(model_int, [])
=======
    return class_names.get(model_int)

def get_class_names_path(classes_path):
    """
    Get the class names based on the model path.

    Args:
        path (str): Path to the selected model file.

    Returns:
        list: List with the selected classes.
    """
    with open(classes_path, "r") as f:
        class_names = f.read().splitlines()
    return class_names

>>>>>>> 4588d0e (had to update stuff in order to run it in a docker container)

def main():
    """
    Main function to execute the script. Parses arguments, loads the model, performs classification,
    and saves the results.
    """
    start_time = time.time()
    args = parse_arguments()
<<<<<<< HEAD
    
    if not os.path.exists(args.jpg_dir):
        print(f"Error: The input directory '{args.jpg_dir}' does not exist.")
        return
    if not os.path.exists(args.out_dir):
        print(f"Error: The output directory '{args.out_dir}' does not exist. Creating it now.")
        os.makedirs(args.out_dir)
    
    model_path = get_model_path(args.model)
    class_names = get_class_names(args.model)
    
    if not class_names or not model_path or not os.path.exists(model_path):
        print("Error: Invalid model selection or model file not found.")
        return
    
    try:
        # Load model
        model = label_processing.tensorflow_classifier.get_model(model_path)
    except Exception as e:
        print(f"Error loading model: {e}")
        return
    
    try:
        # Perform classification and save results
        df = label_processing.tensorflow_classifier.class_prediction(model, class_names, args.jpg_dir, out_dir=args.out_dir)
        label_processing.tensorflow_classifier.filter_pictures(args.jpg_dir, df, out_dir=args.out_dir)
    except Exception as e:
        print(f"Error during classification: {e}")
        return
    
    print(f"Finished in {round(time.perf_counter() - start_time, 2)} seconds")
=======
    print(args.model)
    #handle model path
    if not args.model_path and args.model:
        model_path = get_model_path(args.model)
    elif not args.model and args.model_path and args.classes_path:
        model_path = args.model_path
    else:
        raise ValueError("Please provide either a model number or a model path together with a class names path.")

    if args.model:
        class_names = get_class_names(args.model)
    else:
        class_names = get_class_names_path(args.classes_path)
    
    jpeg_dir = args.jpg_dir
    out_dir = args.out_dir

    # Call the Model
    model = label_processing.tensorflow_classifier.get_model(model_path)

    # Model Predictions and save CSV
    df = label_processing.tensorflow_classifier.class_prediction(model, class_names, jpeg_dir, out_dir=out_dir)

    # Save classified pictures
    label_processing.tensorflow_classifier.filter_pictures(jpeg_dir, df, out_dir=out_dir)

    end_time = time.time()
    duration = end_time - start_time
    print(f"Total time taken: {duration} seconds")
>>>>>>> 4588d0e (had to update stuff in order to run it in a docker container)

if __name__ == '__main__':
    main()