# Import required libraries
import pandas as pd
import plotly.express as px
import plotly.graph_objs as go
from pathlib import Path

# Suppress warnings
import warnings
warnings.filterwarnings('ignore')

# Function to calculate IOU
def calculate_iou(pred_coords: tuple[float, float, float, float], 
                  gt_coords: tuple[str, float, float, float, float]) -> float:
    """
    Calculates IOU scores by comparing the ground truth and predicted 
    segmentation coordinates.

    Args:
        pred_coords (tuple): coordinates for predicted bounding box
        gt_coords (tuple): coordinates for ground truth bounding box
    
    Returns:
        iou (float): IOU score
    """
    # Extract bounding boxes coordinates
    xmin_pred, ymin_pred, xmax_pred, ymax_pred = pred_coords
    _, xmin_gt, ymin_gt, xmax_gt, ymax_gt = gt_coords
    
    # Get the coordinates of the intersection rectangle
    x0_I = max(xmin_pred, xmin_gt)
    y0_I = max(ymin_pred, ymin_gt)
    x1_I = min(xmax_pred, xmax_gt)
    y1_I = min(ymax_pred, ymax_gt)
    
    # Calculate width and height of the intersection area
    width_I = x1_I - x0_I 
    height_I = y1_I - y0_I  
    
    # Handle the negative value width or height of the intersection area
    if width_I < 0: width_I = 0
    if height_I < 0: height_I = 0
    
    # Calculate the intersection area:
    intersection = width_I * height_I   
    
    # Calculate the union area:
    width_A, height_A = xmax_pred - xmin_pred, ymax_pred - ymin_pred
    width_B, height_B = xmax_gt - xmin_gt, ymax_gt - ymin_gt
    union = (width_A * height_A) + (width_B * height_B) - intersection   
    
    # Calculate the IOU:
    iou = intersection / union      
    return iou

# Function to compare predictions with ground truth
def comparison(df_pred_filename: pd.DataFrame, df_gt_filename: pd.DataFrame) -> pd.DataFrame:
    """
    For one unique jpg filename, this function uses the bounding box-coordinates 
    of each predicted label and calculates for every label of the ground truth 
    the iou-score. Then it takes the maximum score and adds it to the dataframe. 

    Args:
        df_pred_filename (pd.DataFrame): subdataframe of predicted labels 
            containing all the rows belonging to one filename
        df_gt_filename (pd.DataFrame): subdataframe of ground truth 
            containing all the rows belonging to one filename

    Returns:
        pd.DataFrame: new sub-dataframe with coordinates of ground truth and 
            predicted labels as well as the (max) iou score
    """
    max_scores = []
    max_coords = {'class_gt': [], 'xmin_gt': [], 'ymin_gt': [], 'xmax_gt': [], 'ymax_gt': []}

    for _, row_pred in df_pred_filename.iterrows():
        max_score = 0
        pred_coords = (
            row_pred["xmin_pred"], 
            row_pred["ymin_pred"], 
            row_pred["xmax_pred"], 
            row_pred["ymax_pred"]
        )
        max_coord = {'class_gt': None, 'xmin_gt': None, 'ymin_gt': None, 'xmax_gt': None, 'ymax_gt': None}

        for _, row_gt in df_gt_filename.iterrows():
            gt_coords = (
                row_gt["class_gt"], 
                row_gt["xmin_gt"], 
                row_gt["ymin_gt"], 
                row_gt["xmax_gt"], 
                row_gt["ymax_gt"]
            )
            iou = calculate_iou(pred_coords, gt_coords)

            if iou > max_score:
                max_score = iou
                max_coord = {
                    'class_gt': row_gt["class_gt"],
                    'xmin_gt': row_gt["xmin_gt"],
                    'ymin_gt': row_gt["ymin_gt"],
                    'xmax_gt': row_gt["xmax_gt"],
                    'ymax_gt': row_gt["ymax_gt"]
                }

        max_scores.append(max_score)
        for key, value in max_coord.items():
            max_coords[key].append(value)

    df_pred_filename["score"] = max_scores
    for key, values in max_coords.items():
        df_pred_filename[key] = values

    return df_pred_filename

# Function to concatenate predictions and ground truth with IOU scores
def concat_frames(df_pred: pd.DataFrame, df_gt: pd.DataFrame) -> pd.DataFrame:
    """
    Concats predicted and groundtruth dataset with the coordinates' IOU scores.

    Args:
        df_pred (pd.DataFrame): dataframe with predicted bounding boxes from segmentation
        df_gt (pd.DataFrame): dataframe containing the groundtruth 

    Returns:
        pd.DataFrame: Concatenated dataframe with IOU scores.
    """
    # Ensure column names are correct before processing
    df_pred.rename(columns={"class": "class_pred", "xmin": "xmin_pred", "ymin": "ymin_pred", "xmax": "xmax_pred", "ymax": "ymax_pred"}, inplace=True)
    df_gt.rename(columns={"class": "class_gt", "xmin": "xmin_gt", "ymin": "ymin_gt", "xmax": "xmax_gt", "ymax": "ymax_gt"}, inplace=True)
    
    frames: list[pd.DataFrame] = []
    for element in df_pred.filename.unique():
        df_pred_filename = df_pred[df_pred.filename == element]
        df_gt_filename = df_gt[df_gt.filename == element]
        new_frame = comparison(df_pred_filename, df_gt_filename)
        frames.append(new_frame)
    df = pd.concat(frames)
    return df

# Function to create a box plot of IOU scores
def box_plot_iou(df_concat: pd.DataFrame, accuracy_txt_path: str = None) -> go.Figure:
    """
    Creates a unified box plot of the IOU scores for all classes.

    Args:
        df_concat (pd.DataFrame): Dataframe with predicted and groundtruth bounding boxes.
        accuracy_txt_path (str): File path to save accuracy percentages in a text file.

    Returns:
        go.Figure: Plotly graph object for visualization.
    """
    # Create a single box plot without splitting into categories
    fig = px.box(
        df_concat,
        y="score",
        points="all",
        title="IOU Scores Distribution",
        labels={"score": "IOU Score"}
    )

    # Update layout for better aesthetics
    fig.update_layout(
        title=dict(
            text="Label Detection IOU Scores Distribution", 
            x=0.5,  # Center the title
            font=dict(size=20, color='black'),  # Increase font size and color
            pad=dict(t=20),  # Add padding to the top for better spacing
        ),
        yaxis=dict(
            title="IOU Score",
            title_font=dict(size=18),  # Larger y-axis title font
            tickfont=dict(size=14),  # Larger tick font size
            showgrid=True,  # Show grid lines for better readability
            gridcolor='lightgray',  # Lighter grid lines for better appearance
        ),
        xaxis=dict(
            title="Classes",  # Label the x-axis if needed, depending on data
            title_font=dict(size=18),  # Larger x-axis title font
            tickfont=dict(size=14),  # Larger tick font size
            showgrid=True,  # Show grid lines for better readability
            gridcolor='lightgray',  # Lighter grid lines for better appearance
        ),
        boxmode="group",  # This groups the box plots by class
        plot_bgcolor="white",  # Set background color to white for a cleaner look
        paper_bgcolor="white",  # Set paper background color
        showlegend=False,  # Disable legend as it's not needed
        margin=dict(l=50, r=50, t=100, b=50),  # Adjust margins for better spacing
    )

    # Calculate overall accuracy and save to text file if specified
    accuracy_percentage = df_concat['score'].mean() * 100

    if accuracy_txt_path:
        accuracy_txt_path = Path(accuracy_txt_path)
        with open(accuracy_txt_path, 'w') as f:
            f.write(f"Overall Accuracy Percentage: {accuracy_percentage:.2f}%\n")

    return fig
