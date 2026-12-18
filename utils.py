"""Module containing utility functions for text, image preprocessing and ML model loading"""

import torch
import streamlit as st
from transformers import pipeline


@st.cache_resource(show_spinner=False, ttl=86400)  # cache for a day
def load_image_classifier(model_name):
    """Load and cache the specified image classification model"""
    return pipeline(
        task="image-classification",
        model=model_name,
        device=0 if torch.cuda.is_available() else -1,  # Prefer GPU
    )


def preprocess_image(image):
    """Preprocess image for classification by ensuring correct RGB (3 channel) format"""
    return image if image.mode == "RGB" else image.convert("RGB")


def truncate_text(text, max_length):
    """Truncate string exceeding max length to max length"""
    return text if len(text) <= max_length else text[:max_length] + "..."
