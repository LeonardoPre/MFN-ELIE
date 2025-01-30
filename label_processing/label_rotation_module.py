def get_predicted_angles(model: tf.keras.Model, images: np.ndarray) -> list:
    """
    Predict angles for a list of images using a trained model.

    Args:
        model (tf.keras.Model): Trained model.
        images (np.ndarray): List of images.

    Returns:
        list: List of predicted angles.
    """
    predictions = model.predict(images)
    return np.argmax(predictions, axis=1)

def predict_angles(input_image_dir: str, output_image_dir: str) -> None:
    """
    Load a trained model, predict angles for input images, and rotate images accordingly.

    Args:
        input_image_dir (str): Directory containing input images.
        output_image_dir (str): Directory to save rotated images.

    Returns:
        None
    """
    model_path = '../../models/rotation_model.h5'
    if not os.path.exists(model_path):
        print(f"Error: Model file '{model_path}' not found.")
        return

    model = load_model(model_path)
    model.compile(optimizer=tf.keras.optimizers.legacy.Adam(learning_rate=0.0001), 
                  loss='categorical_crossentropy', metrics=['accuracy'])

    image_paths = get_image_paths(input_image_dir)
    images = load_images(image_paths)
    
    # Call the renamed function
    predicted_angles = get_predicted_angles(model, images)

    rotate_images(image_paths, predicted_angles, output_image_dir)
