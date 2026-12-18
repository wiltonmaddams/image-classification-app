#!/usr/bin/env python3
"""Module containing main application"""

import io
from datetime import datetime
import streamlit as st
import pandas as pd
from PIL import Image
from analysis import classify_image
from components import (
    analytics_dashboard,
    prediction_chart,
    prediction_label,
    prediction_history_record,
)
from utils import load_image_classifier

# Configure Streamlit page settings
st.set_page_config(
    page_title="AI Image Classification Dashboard",
    page_icon="🖼️",
    layout="wide",
    initial_sidebar_state="expanded",  # Helps user know to select a model
)

# Initialize basic session state variables
if "analyzed_images" not in st.session_state:
    st.session_state.analyzed_images = []
if "classifier" not in st.session_state:
    st.session_state.classifier = None

# Main Section
st.title("🖼️ AI Image Classification Dashboard")
st.text("Classify images using one of two AI vision models from Hugging Face.")
st.text("Upload your images and obtain predictions with confidence scores and detailed analytics.")

# Display model status in main content section
if st.session_state.classifier:
    st.success("Selected model is loaded and ready!", icon="✅")
else:
    st.info(
        "Please first load a model from the Configuration sidebar on the left to enable analysis.",
        icon="ℹ️",
    )

# Configuration Sidebar
with st.sidebar:
    st.header("🛠️ Configuration")

    # Model selection with friendlier display names and values as the actual model names
    model_options = {
        "(Recommended) google/vit-base-patch16-224": "google/vit-base-patch16-224",
        "(Faster) microsoft/resnet-50": "microsoft/resnet-50",
    }
    model_display_name = st.selectbox("Choose Model", model_options.keys())

    # Get the actual model name on HF using the value from the dictionary
    model_name_hf = model_options[model_display_name]

    # Analysis Options
    st.subheader("Analysis Options")
    top_k = st.slider(
        "Top K Predictions",
        1,
        10,
        5,
        help="The number of prediction classes to be returned",
        on_change="ignore",
    )  # Avoid re-running after change
    confidence_threshold = st.slider(
        "Confidence Threshold",
        0,
        1.0,
        0.1,
        help="Minimum confidence necessary to green-light result",
        on_change="ignore",
    )

    # Load model button
    if st.button("🚀 Load Model", type="primary"):
        with st.spinner(f"Loading model: {model_name_hf}..."):
            try:
                # Set the model in session state to avoid re-downloading
                st.session_state.classifier = load_image_classifier(model_name_hf)
                st.success("Model loaded successfully!", icon="✅")
                st.balloons()
            # Broadly catching all exceptions
            # for now but would handle specific errors
            # with more granular handling once known
            except Exception as e:
                st.error(f"Error loading model: {e}")

# Main Section Tabs
tab1, tab2, tab3 = st.tabs(["📷 Single Image", "📂 Image History", "📊 Results & Analytics"])

# Tab 1: Single Image Section
with tab1:
    st.header("Single Image Classification")
    st.text("Select an image using the file picker or drag and drop, then click `Classify Image`")
    st.divider(gap="xsmall")

    # File uploader
    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        # Try to open the image
        try:
            image = Image.open(uploaded_file)
        # Broadly catching all exceptions
        # for now but would handle specific errors
        # with more granular handling once known
        except Exception as e:
            st.error(f"Error loading image file: {e}")

        # Use a two column layout
        col1, col2 = st.columns(2)

        with col1:
            # Render the image in the first column
            classify_button = st.button(
                "🔍 Classify Image",
                type="primary",
                disabled=not st.session_state.classifier,
                help=(
                    "Please select a model to enable image classification"
                    if not st.session_state.classifier
                    else ""
                ),
            )
            if image:
                st.image(image, caption="Your uploaded image", width="content")

        with col2:
            # Classification button and logic
            if classify_button:
                if not st.session_state.classifier:
                    st.error("Please select a model to enable image classification")
                else:
                    with st.spinner("🧠 Classifying image..."):
                        try:
                            predictions = classify_image(image, st.session_state.classifier, top_k)
                        # Broadly catching all exceptions
                        # for now but would handle specific errors
                        # with more granular handling once known
                        except Exception as e:
                            st.error("Error classifying image: {e}")
                            predictions = None

                        if predictions:
                            # Add the predictions to session state
                            st.session_state.analyzed_images.append(
                                {
                                    "name": uploaded_file.name,
                                    "predictions": predictions,
                                    "timestamp": datetime.now(),
                                    "image": image,
                                }
                            )

                            # Display the prediction results
                            st.subheader(
                                "🎯 Predictions",
                                help="Predictions are ranked according "
                                "to the model's confidence score",
                            )

                            # Loop through predictions and display with emoji indicators
                            for i, pred in enumerate(predictions):
                                prediction_label(
                                    i + 1,
                                    pred,
                                    "🟢" if pred["score"] > confidence_threshold else "🟡",
                                )

                            st.divider(gap="xsmall")
                            # Render the prediction label/confidence score chart
                            prediction_chart(predictions)

# Tab 2: Image History Section
with tab2:
    st.header("Classification History")
    st.text("Includes all image classifications performed during the current session")
    st.divider(gap="xsmall")

    # Check if images exist and display count
    if st.session_state.analyzed_images and len(st.session_state.analyzed_images) > 0:
        # Display the count
        st.markdown(f"**Total images classified**: {len(st.session_state.analyzed_images)}")

        # Display previous classifications
        # Loop through images in reverse order
        for _, img_data in enumerate(reversed(st.session_state.analyzed_images)):
            prediction_history_record(img_data)
    else:
        st.info(
            "No results yet. History will be available once images have been uploaded and classified."
        )

# Tab 3: Results & Analytics Section
with tab3:
    st.header("Results and Analytics")
    st.text("Includes all image classifications performed during the current session")
    st.divider(gap="xsmall")

    if st.session_state.analyzed_images and len(st.session_state.analyzed_images) > 0:
        # Render the dashboard
        analytics_dashboard(st.session_state.analyzed_images)

        # Detailed results table and export
        st.markdown("### Detailed Results")

        # Parse/construct the data for the detailed results
        detailed_results = []
        for img_data in st.session_state.analyzed_images:
            top_prediction = img_data["predictions"][0]
            detailed_results.append(
                {
                    "Image": img_data["name"],
                    "Top Prediction": top_prediction["label"],
                    "Confidence": f"{top_prediction['score']:.2%}",
                    "Timestamp": img_data["timestamp"].strftime("%Y-%m-%d %H:%M:%S"),
                }
            )

        # Create a DataFrame for rendering a table and supporting download
        results_df = pd.DataFrame(detailed_results)
        st.dataframe(results_df, width="stretch", hide_index=True)

        # Download functionality
        csv_buffer = io.StringIO()
        # Write the DataFrame to the allocated buffer
        results_df.to_csv(csv_buffer, index=False)  # remove the index col
        st.download_button(
            label="📥 Download Results as CSV",
            data=csv_buffer.getvalue(),
            file_name=f"image_classification_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv",
        )

        # Clear results functionality
        if st.button("🗑️ Clear All Results"):
            # Clear analyzed_images and rerun
            st.session_state.analyzed_images = []
            st.rerun()
    else:
        st.info(
            "No results yet. Analytics will be available "
            "once images have been uploaded and classified."
        )
