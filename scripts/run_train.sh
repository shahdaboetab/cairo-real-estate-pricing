#!/bin/bash

# Activate the conda environment
conda activate cairo-real-estate-pricing

# Run the model training script
python src/cairo_pricing/models/train.py

# Deactivate the conda environment
conda deactivate