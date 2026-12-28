# 🖼️ AI Image Classification Dashboard

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-app-FF4B4B?logo=streamlit&logoColor=white)
![Hugging Face](https://img.shields.io/badge/🤗-Transformers-FFD21E)
![License](https://img.shields.io/badge/License-CC_Attribution_NonCommercial_4.0_International-green)

This repository contains the code of a web application built with the [Streamlit](https://streamlit.io/) framework. It enables a user to first select an AI computer vision classification model from [Hugging Face](https://huggingface.co/models), upload in image, and finally analyze it discover a range of predictions + confidence scores for the image's content. Users can also view analytics for all images classified during the session.

> View the deployed application here: [Image Classification App](https://image-classification-app-gumeypckbyzyaujilylzyd.streamlit.app)

## 🗂️ Table of Contents

- [Description](#-description)
- [Features](#-features)
- [Sample Screenshots](#-sample-screenshots)
- [Installation/Usage](#-installationusage)
- [Technologies](#-technologies)
- [Limitations/Shortcomings](#-limitationsshortcomings)
- [License](#-license)
- [Acknowledgments](#-acknowledgments)

## 📖 Description

The **AI Image Classification Dashboard** is a [Streamlit](https://streamlit.io/) web application that classifies images using pretrained vision models from [Hugging Face](https://huggingface.co/). Upload a JPG or PNG, and the app returns the top K predicted labels ranked by confidence score.

It doesn't stop at a single answer - every classification is saved to your session so you can browse past results, explore charts of your predictions, and export everything to CSV.

## ✨ Features

- 🤖 **Two models to choose from**
  - `google/vit-base-patch16-224` (recommended, Vision Transformer - [View the model card](https://huggingface.co/google/vit-base-patch16-224))
  - `microsoft/resnet-50` (faster, classic Convolutional Neural Network - [View the model card](https://huggingface.co/microsoft/resnet-50))
- 📷 **Simple image upload** with drag-and-drop support (JPG, JPEG, PNG) and automatic conversion to RGB channels
- 🎯 **Top-K predictions**: choose how many labels (1–10) the model returns
- 🚦 **Confidence indicators**: 🟢 for predictions equal to or above your configured threshold, 🟡 for those below
- 📊 **Interactive confidence chart** showing the score for each predicted label
- 📂 **Session history**: revisit every image you classified, with its top predictions in collapsible cards
- 📈 **Analytics dashboard**: total images, total predictions, average confidence, most common prediction, a top 10 class chart, and a confidence score histogram
- 📥 **CSV export** of your results, plus a one-click button to clear the session
- ⚡ **GPU acceleration** used automatically when available, with models cached so they aren't re-downloaded


## 📸 Sample Screenshots

<img src="./figures/configuration.png" alt="Model selection and configuration" height="500" width="auto" />
<br><br>
<img src="./figures/image_result.png" alt="File select and prediction result" height="auto" width="auto" />
<p><sub>Photo credit: "<a href="https://www.flickr.com/photos/rkleine/4405650393/">Golden Retriever Puppy</a>" by <a href="https://www.flickr.com/photos/rkleine/">Rob Kleine</a> is licensed under <a href="https://creativecommons.org/licenses/by-nc/2.0/deed.en">CC BY-NC 2.0</a></sub></p>
<br>
<img src="./figures/image_history.png" alt="Image classification history" height="auto" width="auto" />
<p><sub>Photo credit: "<a href="https://www.flickr.com/photos/peterm7/7817109956">Edward Cosgrave Tractor Run 2012</a>" by <a href="https://www.flickr.com/photos/peterm7/">Peter Mooney</a> is licensed under <a href="https://creativecommons.org/licenses/by-sa/2.0/deed.en">CC BY-SA 2.0</a></sub></p>
<br>
<img src="./figures/analytics.png" alt="Results and Analytics Table" height="auto" width="auto" />

## 🚀 Installation/Usage

### 📋 Requirements

- **Python 3.11+** (multiple packages require >= 3.11.0)
- **pip** (or another Python package manager, but pip is recommended)
- An Internet connection on first run (models are downloaded from Hugging Face)
- *Optional:* a CUDA-capable GPU. It's used automatically if available, otherwise the app runs on CPU.

**Python packages** (pinned to patch/security updates only in `requirements.txt`):

| Package | Version |
|---|---|
| pandas | ~=3.1.2 |
| pillow | ~=13.0.0 |
| plotly | ~=7.2.0 |
| streamlit | ~=1.68.0 |
| torch | ~=2.15.0 |
| transformers | ~=5.27.1 |

### 🏗️ Project Structure

```
.
├── figures/ # Screenshots for README
├── analysis.py # Image classification
├── components.py # UI components
├── utils.py # Text and image preprocessing utils
├── app.py # Main application
├── requirements.txt # Dependencies
└── README.md # Project description
```

### 🛠️ Installation

1. **Clone or download** the project, then move into its folder:
   ```bash
   cd <project-folder>
   ```
2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv .venv
   ```
3. **Activate it:**
   ```bash
   # macOS / Linux
   source .venv/bin/activate

   # Windows
   .venv\Scripts\activate
   ```
4. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### ▶️ Running the app

1. **Start the local Streamlit server:**
   ```bash
   streamlit run app.py
   ```
2. **Open** the local URL shown in your terminal (usually http://localhost:8501).
3. **Load a model:** in the sidebar, pick a model and click **🚀 Load Model**. The first load downloads the model, so give it a moment. Subsequent loads will use the cached model (up to 1 day before flushing) and be much faster.
4. **Classify an image:** in the **📷 Single Image** tab, upload an image or drag/drop and click **🔍 Classify Image**.
5. **Browse past results** in the **📂 Image History** tab.
6. **Explore your data** in the **📊 Results & Analytics** tab, where you can also download a CSV or clear your results.

> 💡 **Tip:** Use the **Top K Predictions** and **Confidence Threshold** sliders in the sidebar to control how many labels are returned and when a prediction is marked 🟢 instead of 🟡.


## 🧰 Technologies

| Tool | Purpose |
|---|---|
| 🐍 **Python** | Core language |
| 🎈 **Streamlit** | Web UI and session state, all written in Python |
| 🤗 **Transformers** | Image classification pipelines |
| 🔥 **PyTorch** | Model inference (w/ GPU support when available) |
| 🐼 **pandas** | Results tables and CSV export |
| 📉 **Plotly** | Interactive charts |
| 🖼️ **Pillow** | Image loading and RGB conversion |


## 🚧 Limitations/Shortcomings

While the purpose of this project is to create a simple proof-of-concept AI web application written entirely in Python, it is worth mentioning a few opportunities for optimization and improvement.

In a production web application, more sophisticated internal state management/persistence mechanisms, event handling, separation of UI from application logic, error handling, logging, user signup/authentication, caching strategies, and integrations with some database layer or an internal/external API would all be required. This would almost certainly necessitate the use of more advanced, front-end specific frameworks such as React in conjunction with supporting JavaScript/TypeScript packages, but again, Streamlit is primarily intended to be used to create web applications quickly using Python.


## 📄 License

This project is licensed under the **Creative Commons Attribution-NonCommercial 4.0 International** license.

You can view the terms of that license here:
[https://creativecommons.org/licenses/by-nc/4.0/](https://creativecommons.org/licenses/by-nc/4.0/)


## 🙏 Acknowledgments

This project was inspired by the [Codecademy](https://codecademy.com) course _Build AI Applications with Streamlit_. In that course, students are guided through the steps to build a basic first version of this application. Since forking from that, additional modifications and customizations were made to enhance code organization, modularity, functionality and robustness.