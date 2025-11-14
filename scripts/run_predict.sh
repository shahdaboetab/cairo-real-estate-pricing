#!/bin/bash

# Activate the conda environment
source activate your_environment_name

# Run the prediction script
python src/cairo_pricing/models/predict.py --input data/processed/dataset_processed.csv --output results/predictions.csv

# Deactivate the conda environment
source deactivate