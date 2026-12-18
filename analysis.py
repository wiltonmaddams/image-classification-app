"""Module containing functions used for image classification"""

from utils import preprocess_image


def classify_image(image, classifier, top_k=5):
    """Classify a single image"""
    # First preprocess the image to ensure the correct format
    return classifier(preprocess_image(image), top_k=top_k)
