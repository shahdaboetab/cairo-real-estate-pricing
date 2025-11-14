# Cairo Real Estate Pricing

**Overview:**  
This project aims to build a predictive model for apartment prices in New Cairo, focusing on 2–3 bedroom apartments. The goal is to achieve a Mean Absolute Error (MAE) of less than EGP 150,000.

**Project Structure:**
- **notebooks/**: Contains Jupyter notebooks for exploratory data analysis, feature engineering, model training, and evaluation.
- **data/**: Includes raw and processed datasets.
- **src/**: Contains the source code for data loading, preprocessing, feature engineering, model training, evaluation, and visualization.
- **models/**: Stores the trained model and related documentation.
- **reports/**: Contains figures and reports summarizing the analysis and model performance.
- **tests/**: Includes unit tests for the project.
- **scripts/**: Contains shell scripts for running training and prediction processes.
- **docs/**: Provides architectural documentation for the project.

**Installation Instructions:**
1. Clone the repository:
   ```
   git clone <repository-url>
   cd cairo-real-estate-pricing
   ```
2. Set up the environment using Conda:
   ```
   conda env create -f environment.yml
   conda activate cairo-real-estate-pricing
   ```
   Alternatively, you can install the required packages using pip:
   ```
   pip install -r requirements.txt
   ```

**Usage Guidelines:**
- To run the exploratory data analysis, open the `notebooks/01_eda.ipynb` notebook.
- For feature engineering, use the `notebooks/02_feature_engineering.ipynb` notebook.
- Train the models using the `notebooks/03_model_training.ipynb` notebook.
- Evaluate the model performance in the `notebooks/04_evaluation.ipynb` notebook.
- Use the scripts in the `scripts/` directory to automate training and prediction processes.

**License:**  
This project is licensed under the MIT License. See the LICENSE file for more details.