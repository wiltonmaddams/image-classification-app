"""Module containing functions used to generate UI components"""

import pandas as pd
import plotly.express as px
import streamlit as st

from utils import truncate_text


def prediction_label(rank, prediction, confidence_color=None):
    """Renders the details of a prediction"""
    confidence_color = f"{confidence_color} " if confidence_color else ""
    st.write(f"**{rank}**: {confidence_color}{prediction['label']} - *{prediction['score']:.2%}*")


def prediction_history_record(img_data):
    """Renders the analyzed image data in an expander"""
    # Create an expander with filename and timestamp
    with st.expander(f"{img_data['name']} - {img_data['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}"):
        # Use two columns for display
        col1, col2 = st.columns(2)

        with col1:
            st.image(img_data["image"], caption=img_data["name"], width="content")

        with col2:
            st.markdown(
                "**Top Predictions**",
                help="Shows up to the top 5 predictions ranked by confidence score",
            )
            # Display top 3 predictions
            for i, pred in enumerate(img_data["predictions"][:5]):
                prediction_label(i + 1, pred)


def prediction_chart(predictions):
    """Creates a horizontal bar chart of prediction labels/confidence scores"""
    if not predictions or len(predictions) == 0:
        return None

    df = pd.DataFrame(predictions)
    # Create bar chart
    chart = (
        px.bar(
            df,
            x="score",
            y="label",
            color="label",
            orientation="h",
        )
        .update_layout(
            yaxis_title=None,
            xaxis_title="Score",
            xaxis={"showgrid": True},
            title={"text": "Confidence Scores", "x": 0.5, "xanchor": "center"},
            showlegend=False,
            margin={"l": 0, "r": 0, "b": 0},
        )
        .update_yaxes(
            categoryorder="total descending",
            tickmode="array",
            tickvals=df["label"],
            ticktext=[truncate_text(label, 15) for label in df["label"]],
        )
    )
    # Display the chart
    st.plotly_chart(chart, width="stretch", height="stretch")


def analytics_dashboard(analyzed_images):
    """Creates analytics and charts for statistical analysis of all analyzed images"""
    # Prepare data from analyzed_images
    all_predictions = []
    for img_data in analyzed_images:
        for pred in img_data["predictions"]:
            all_predictions.append(
                {
                    "image_name": img_data["name"],
                    "label": pred["label"],
                    "score": pred["score"],
                    "timestamp": img_data["timestamp"],
                }
            )

    # Create a DataFrame from the predictions
    df = pd.DataFrame(all_predictions)

    # Create four columns to render metrics
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Images", len(analyzed_images))

    with col2:
        st.metric("Total Predictions", len(df))

    with col3:
        avg_confidence = df["score"].mean()
        st.metric("Average Confidence", f"{avg_confidence:.2%}")

    with col4:
        # If there are multiple modes, render a helper
        if len(df["label"].mode()) > 1:
            top_class = "Multiple"
        else:
            top_class = df["label"].mode().iloc[0] if not df.empty else "None"
        st.metric(
            "Most Common Prediction",
            top_class,
            help="Includes all predictions, not just those with "
            "the highest confidence score from a classification attempt",
        )

    st.divider(gap="small")

    # Create visualizations
    col1, col2 = st.columns(2)

    # Top 10 Predicted Classes
    with col1:
        # Create bar chart
        chart = (
            px.bar(
                df["label"].value_counts(0).head(10).reset_index(),
                x="count",
                y="label",
                color="label",
                orientation="h",
            )
            .update_layout(
                yaxis_title=None,
                xaxis_title="Count",
                xaxis={"showgrid": True},
                title={"text": "Top 10 Predicted Classes", "x": 0.5, "xanchor": "center"},
                showlegend=False,
            )
            .update_yaxes(
                categoryorder="total descending",
                tickmode="array",
                tickvals=df["label"],
                ticktext=[truncate_text(label, 15) for label in df["label"]],
            )
        )
        # Display the chart
        st.plotly_chart(chart, width="stretch", height="stretch")

    # Confidence distribution
    with col2:
        # Create histogram
        chart = px.histogram(
            df,
            x=df["score"],
            nbins=20,
            labels={"score": "Confidence Score"},
            title="Confidence Score Distribution",
        ).update_layout(yaxis_title={"text": "Count"}, title={"x": 0.5, "xanchor": "center"})
        # Display the chart
        st.plotly_chart(chart, height="stretch", config={"title": {"x": 0.5}})
