"""
yolo_utils.py

Utility functions for YOLOv10 object detection using Ultralytics.
"""

import logging
from pathlib import Path
from ultralytics import YOLO

def setup_logger():
    """Configure logger format and level."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
    )

def load_model(model_path: str) -> YOLO:
    """
    Load the YOLO model from the specified path.
    
    Args:
        model_path (str): Path to the YOLO model weights.
    
    Returns:
        YOLO: Loaded YOLO model.
    """
    try:
        model = YOLO(model_path)
        logging.info(f"Loaded YOLO model from: {model_path}")
        return model
    except Exception as e:
        logging.error(f"Error loading model: {e}")
        raise

def run_inference(model: YOLO, image_path: str):
    """
    Perform object detection on the provided image.
    
    Args:
        model (YOLO): Loaded YOLO model.
        image_path (str): Path to the image file.
    
    Returns:
        results: YOLO detection results.
    """
    if not Path(image_path).is_file():
        msg = f"Image file not found at {image_path}"
        logging.error(msg)
        raise FileNotFoundError(msg)
    
    logging.info(f"Running inference on {image_path}")
    results = model(image_path)
    logging.info("Inference completed")
    return results

def save_results(results, output_folder: str = "output"):
    """
    Save the annotated images with detections to disk.
    
    Args:
        results: YOLO inference results.
        output_folder (str): Directory to save images.
    """
    output_path = Path(output_folder)
    output_path.mkdir(parents=True, exist_ok=True)
    logging.info(f"Saving results to {output_path.resolve()}")
    
    for i, result in enumerate(results):
        save_path = output_path / f"annotated_{i}.jpg"
        result.save(save_path)
        logging.info(f"Saved annotated image: {save_path}")


