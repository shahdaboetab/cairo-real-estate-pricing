import pytest
from src.cairo_pricing.models.train import train_model
from src.cairo_pricing.models.evaluate import evaluate_model
from src.cairo_pricing.models.predict import make_predictions

def test_train_model():
    # Mock data for testing
    X_train = [[100, 2, 1, 3, 5, 2000, 2, 0.5]]
    y_train = [300000]
    
    model = train_model(X_train, y_train)
    
    assert model is not None, "Model should be trained and not None"

def test_evaluate_model():
    # Mock data for testing
    y_true = [300000]
    y_pred = [290000]
    
    mae, rmse, r2 = evaluate_model(y_true, y_pred)
    
    assert mae >= 0, "Mean Absolute Error should be non-negative"
    assert rmse >= 0, "Root Mean Squared Error should be non-negative"
    assert -1 <= r2 <= 1, "R² should be between -1 and 1"

def test_make_predictions():
    # Mock model and data for testing
    class MockModel:
        def predict(self, X):
            return [290000]  # Mock prediction
    
    model = MockModel()
    X_test = [[100, 2, 1, 3, 5, 2000, 2, 0.5]]
    
    predictions = make_predictions(model, X_test)
    
    assert len(predictions) == len(X_test), "Predictions length should match test data length"
    assert predictions[0] == 290000, "Prediction should match the mocked value"