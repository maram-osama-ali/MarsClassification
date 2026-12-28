# Mars Surface Image Classification

A deep learning project for classifying images of the Martian surface captured by NASA's Mars Science Laboratory (MSL) Curiosity rover.

The project explores the Mars Surface Image Dataset and compares four convolutional neural network approaches, including a transfer-learning model based on ResNet50.

## Project Overview

Given a calibrated Mars surface image, the task is to predict its category among the dataset's predefined image classes. The work covers dataset exploration, image preprocessing, class-distribution analysis, model development, training, and evaluation.

## Dataset

- **Dataset:** Mars Surface Image Dataset (Curiosity Rover)
- **Authors:** Alice Stanboli and Kiri L. Wagstaff
- **Source:** [Zenodo – Mars Surface Image Dataset](https://zenodo.org/records/1049137)
- **DOI:** [10.5281/zenodo.1049137](https://doi.org/10.5281/zenodo.1049137)
- **Images:** 6,691 labeled images
- **Predefined classes:** 25 (24 classes have images in the available splits)
- **Image format:** JPEG

The images were collected by the Curiosity rover using Mastcam Right, Mastcam Left, and MAHLI instruments. The dataset includes official training, validation, and test split files.

> **Dataset availability:** The dataset is not included in this repository. Download it from the Zenodo source above and place the extracted `msl-images` directory in the expected dataset location used by the notebooks. The notebooks currently contain their own path configuration; update only the paths if your local folder layout differs.

## Methods

The project compares four deep learning architectures:

1. **Baseline CNN** – a sequential convolutional neural network.
2. **Custom ResNet** – a residual network using skip connections.
3. **Custom Inception** – an architecture with parallel convolutional branches.
4. **ResNet50 Transfer Learning** – an ImageNet-pretrained ResNet50 with a task-specific classification head and fine-tuning.

The workflow also includes image inspection, resizing and padding, label preparation, stratified splitting for model experiments, training-set balancing, and data augmentation.

## Results

The following results are reported in the model-comparison section of the classification notebook:

| Model | Test Accuracy | Macro F1-score | Weighted F1-score | ROC AUC (OvR) | Training Time |
|---|---:|---:|---:|---:|---:|
| Baseline CNN | 93.33% | 90.57% | 93.52% | 0.9990 | 10.60 min |
| Custom ResNet | 96.41% | 95.78% | 96.44% | 0.9994 | 10.60 min |
| Custom Inception | 95.82% | 93.81% | 95.91% | 0.9989 | 11.66 min |
| ResNet50 Transfer Learning | **99.30%** | **99.04%** | **99.30%** | **1.0000** | 115.15 min |

According to these reported experiments, ResNet50 Transfer Learning achieved the highest test scores, while requiring substantially more training time than the custom architectures.

## Repository Structure

```text
MarsClassification/
├── notebooks/
│   ├── 01_image_data_preprocessing.ipynb
│   └── 02_mars_image_classification_and_evaluation.ipynb
├── src/
│   ├── data/
│   │   └── inspect_dataset.py
│   └── test_tensorflow.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Notebooks

| Notebook | Description |
|---|---|
| `01_image_data_preprocessing.ipynb` | Inspects image files and metadata, prepares processed image data, creates labels and data splits, and prepares datasets for model training. |
| `02_mars_image_classification_and_evaluation.ipynb` | Explores the dataset, analyzes class distributions and image characteristics, trains and evaluates the four model architectures, and compares their results. |

## Technologies

- Python
- TensorFlow and Keras
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Pillow
- Jupyter Notebook

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/maram-osama-ali/MarsClassification.git
   cd MarsClassification
   ```

2. Create and activate a virtual environment (recommended).

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Download and extract the dataset from [Zenodo](https://zenodo.org/records/1049137).

5. Configure the dataset and project paths at the beginning of the relevant notebook to match your environment, then run the notebook cells in order.

## Notes

- The dataset files are not stored in this repository.
- Model metrics and training times above are the results recorded in the notebook; they may vary when experiments are rerun on different hardware or software environments.
