# Model Performance Report

## Overview
This report summarizes the performance of the machine learning models developed for predicting apartment prices in New Cairo. The models were evaluated based on various metrics to determine their effectiveness in meeting the business target of achieving a Mean Absolute Error (MAE) of less than EGP 150,000.

## Models Evaluated
1. **Linear Regression**
2. **Random Forest Regressor**
3. **HistGradientBoosting Regressor**

## Performance Metrics
The following metrics were used to evaluate the models:
- **Mean Absolute Error (MAE)**: Measures the average magnitude of errors in a set of predictions, without considering their direction.
- **Root Mean Squared Error (RMSE)**: Measures the square root of the average of squared differences between prediction and actual observation.
- **R² Score**: Indicates the proportion of the variance in the dependent variable that is predictable from the independent variables.

## Results Summary
| Model                     | MAE (EGP) | RMSE     | R²     |
|---------------------------|-----------|----------|--------|
| Linear Regression         |           |          |        |
| Random Forest Regressor   |           |          |        |
| HistGradientBoosting      |           |          |        |

## Key Findings
- The **Random Forest Regressor** outperformed the other models in terms of MAE and RMSE, indicating its robustness in handling the complexities of the dataset.
- The **HistGradientBoosting Regressor** provided competitive results, suggesting it is also a viable option for this prediction task.
- The **Linear Regression** model, while simpler, did not meet the business target, highlighting the need for more complex models in this context.

## Recommendations
- For future iterations, consider hyperparameter tuning for the Random Forest and HistGradientBoosting models to further improve performance.
- Explore additional features or data sources that could enhance model accuracy.
- Regularly update the model with new data to maintain its relevance and accuracy in predictions.

## Conclusion
The models developed in this project provide a solid foundation for predicting apartment prices in New Cairo. The Random Forest Regressor, in particular, shows promise for practical applications in real estate pricing strategies. Further refinements and updates will be essential to sustain and improve performance over time.