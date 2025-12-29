import argparse
import os
import cv2
import numpy as np
from model import Model

def get_status_from_label(label: str) -> str:
    if label is None:
        return "Unknown"
    
    label_lower = label.lower()
    
    if "ringelmann 3" in label_lower or "ringelmann 4" in label_lower or "ringelmann 5" in label_lower:
        return "VIOLATION (High Opacity)"
    elif "ringelmann 2" in label_lower:
        return "WARNING (Moderate Opacity)"
    elif "chemical vapors" in label_lower:
        return "VIOLATION (Potential Toxic Gas)"
    elif "ringelmann 1" in label_lower or "water vapor" in label_lower:
        return "COMPLIANT (Normal/Low Emission)"
    else:
        return "COMPLIANT (No Emission)"

def process_image(model, image_path, output_dir=None):
    image = cv2.imread(image_path)
    if image is None:
        print(f"Error: Could not read image {image_path}")
        return

    # CLIP works better with RGB
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    # Optional: normalization as seen in webcam.py
    rgb_normalized = cv2.normalize(rgb_image, None, 0, 255, cv2.NORM_MINMAX)
    
    prediction = model.predict(image=rgb_normalized)
    label = prediction.get('label', 'Unknown')
    confidence = prediction.get('confidence', 0.0)
    
    status = get_status_from_label(label)
    
    print(f"File: {os.path.basename(image_path)}")
    print(f"  Prediction: {label}")
    print(f"  Confidence: {confidence:.4f}")
    print(f"  Status:     {status}")
    print("-" * 30)

    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        display = image.copy()
        h, w = display.shape[:2]
        
        color = (0, 255, 0) # Green for compliant
        if "VIOLATION" in status:
            color = (0, 0, 255) # Red
        elif "WARNING" in status:
            color = (0, 165, 255) # Orange
            
        cv2.rectangle(display, (0, 0), (w, 60), (0, 0, 0), -1)
        cv2.putText(display, f"Label: {label[:50]}...", (10, 25), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(display, f"Status: {status} ({confidence:.2f})", (10, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
        
        output_path = os.path.join(output_dir, os.path.basename(image_path))
        cv2.imwrite(output_path, display)

def main():
    parser = argparse.ArgumentParser(description="Gaseous Emission Detection using CLIP")
    parser.add_argument("--input", type=str, required=True, help="Path to an image or a directory of images")
    parser.add_argument("--output", type=str, default="results/emissions", help="Directory to save processed images")
    args = parser.parse_args()

    model = Model()
    
    if os.path.isfile(args.input):
        process_image(model, args.input, args.output)
    elif os.path.isdir(args.input):
        for filename in os.listdir(args.input):
            if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
                image_path = os.path.join(args.input, filename)
                process_image(model, image_path, args.output)
    else:
        print(f"Error: {args.input} is not a valid file or directory")

if __name__ == "__main__":
    main()

