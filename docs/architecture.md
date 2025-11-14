# Cairo Real Estate Pricing Project Architecture

## Overview
The "Cairo Real Estate Pricing" project aims to develop a machine learning model to predict apartment prices for 2–3 bedroom apartments in New Cairo. The project follows a structured approach to data analysis, feature engineering, model training, evaluation, and reporting.

## Project Structure
The project is organized into several key directories and files, each serving a specific purpose:

- **README.md**: Provides an overview of the project, installation instructions, and usage guidelines.
- **LICENSE**: Contains the licensing information for the project.
- **.gitignore**: Specifies files and directories to be ignored by version control.
- **environment.yml**: Defines the environment dependencies for the project, typically for conda.
- **requirements.txt**: Lists the Python packages required for the project, typically for pip.
- **pyproject.toml**: Used for packaging and dependency management in Python projects.

### Notebooks
The `notebooks` directory contains Jupyter notebooks for various stages of the project:
- **01_eda.ipynb**: Exploratory Data Analysis (EDA) to understand the dataset.
- **02_feature_engineering.ipynb**: Focuses on feature engineering for the model.
- **03_model_training.ipynb**: Used for training the machine learning models.
- **04_evaluation.ipynb**: Evaluates the performance of the trained models.

### Data
The `data` directory is structured as follows:
- **raw/**: Contains the raw dataset used for the project.
  - `cairo_real_estate_dataset.csv`: The original dataset.
- **processed/**: Contains the processed dataset after cleaning and transformation.
  - `dataset_processed.csv`: The cleaned dataset ready for modeling.

### Source Code
The `src` directory contains the main source code for the project, organized into submodules:
- **cairo_pricing/**: The main package for the project.
  - **data/**: Contains modules for data loading, preprocessing, and splitting.
    - `load_data.py`: Functions for loading data from various sources.
    - `preprocess.py`: Functions for preprocessing the data.
    - `split.py`: Functions for splitting the dataset into training and testing sets.
  - **features/**: Contains functions for building features from the dataset.
    - `build_features.py`: Functions for feature engineering.
  - **models/**: Contains functions for training, evaluating, and predicting with models.
    - `train.py`: Functions for training machine learning models.
    - `evaluate.py`: Functions for evaluating model performance.
    - `predict.py`: Functions for making predictions.
  - **visualization/**: Contains functions for visualizing data and model results.
    - `viz.py`: Visualization functions.
  - **utils/**: Contains utility functions used throughout the project.
    - `helpers.py`: General helper functions.

### Models
The `models` directory contains:
- `chosen_price_model.joblib`: The saved model after training.
- `README.md`: Documentation related to the models used in the project.

### Reports
The `reports` directory includes:
- **figures/**: Contains figures generated during analysis and reporting.
- `model_report.md`: A report summarizing model performance and findings.

### Tests
The `tests` directory contains unit tests for the project:
- `test_data.py`: Unit tests for data loading and preprocessing functions.
- `test_models.py`: Unit tests for model training and evaluation functions.

### Scripts
The `scripts` directory includes shell scripts for running processes:
- `run_train.sh`: Script to run the model training process.
- `run_predict.sh`: Script to run predictions using the trained model.

## Design Decisions
- The project follows a modular design, separating different functionalities into distinct modules for better maintainability and readability.
- Jupyter notebooks are used for exploratory analysis and prototyping, allowing for an interactive development process.
- The use of a structured directory layout helps in organizing the project components logically, making it easier for collaborators to navigate the project.

## Conclusion
This architecture documentation provides a comprehensive overview of the "Cairo Real Estate Pricing" project, detailing its structure, components, and design decisions. This organization facilitates collaboration, enhances code readability, and supports the reproducibility of the analysis and modeling processes.