# Import third-party libraries
import os
import argparse
import time
import warnings

# Import the necessary module from the 'label_processing' module package
from label_processing.label_rotation_module import predict_angles

# Suppress warning messages during execution
warnings.filterwarnings('ignore')


def parse_arguments() -> argparse.Namespace:
    """
    Parse command-line arguments using argparse.

    Returns:
        argparse.Namespace: Parsed command-line arguments.
    """
    usage = 'rotation.py [-h] -o <output image dir> -i <input image dir>'

    # Define command-line arguments and their descriptions
    parser = argparse.ArgumentParser(
        description="Execute the label_rotation_module.py.",
        add_help=False,
        usage=usage
    )

    parser.add_argument(
        '-h', '--help',
        action='help',
        help='Description of the command-line arguments.'
    )

    parser.add_argument(
        '-o', '--output_image_dir',
        metavar='',
        type=str,
        default=os.getcwd(),
        help=('Directory where the rotated images will be stored.\n'
              'Default is the user current working directory.')
    )

    parser.add_argument(
        '-p', '--model_path',
        metavar='',
        type=str,
        help=('Path to the trained model.')
    )
    parser.add_argument(
        '-i', '--input_image_dir',
        metavar='',
        type=str,
        required=True,
        help=('Directory where the input jpgs are stored.')
    )

    return parser.parse_args()

def validate_paths(input_dir: str, output_dir: str) -> bool:
    """
    Validate the existence of input and output directories.
    
    Args:
        input_dir (str): Path to the input directory.
        output_dir (str): Path to the output directory.
    
    Returns:
        bool: True if both paths are valid, False otherwise.
    """
    if not os.path.exists(input_dir):
        print(f"Error: Input directory '{input_dir}' not found.")
        return False
    if not os.path.exists(output_dir):
        print(f"Warning: Output directory '{output_dir}' does not exist. Creating it now.")
        os.makedirs(output_dir)
    return True

def main():
    """
    Main function to execute the script. Parses arguments, validates directories,
    processes image rotations, and saves the results.
    """
    start_time = time.time()
    args = parse_arguments()
<<<<<<< HEAD
=======
    input_image_dir = args.input_image_dir
    output_image_dir = os.path.join(args.output_image_dir, "rotated")
    model_path = os.path.join(os.path.dirname(__file__), args.model_path)
    if not os.path.exists(input_image_dir):
        print(f"Error: Input directory '{input_image_dir}' not found.")
    elif not os.path.exists(output_image_dir):
        print(f"Error: Output directory '{output_image_dir}' not found.")
    else:
        print(f"\nThe rotated images have been successfully saved in {output_image_dir}")
>>>>>>> c920b03 (pipeline)
    
    if not validate_paths(args.input_image_dir, args.output_image_dir):
        return
    
    try:
        predict_angles(args.input_image_dir, args.output_image_dir)
        print(f"\nThe rotated images have been successfully saved in {args.output_image_dir}")
    except Exception as e:
        print(f"Error during image rotation: {e}")
        return
    
    print(f"Finished in {round(time.perf_counter() - start_time, 2)} seconds")

if __name__ == "__main__":
    main()
