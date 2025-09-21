import cv2

def preprocess_image(img_path):
    print(f"Reading image from: {img_path}")
    img = cv2.imread(img_path)
    if img is None:
        raise FileNotFoundError(f"Image not found or unreadable: {img_path}")

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # Add further image cleanup, perspective correction here if needed
    return gray
