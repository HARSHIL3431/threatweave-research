"""Req 16: frozen detector artifacts and thresholds remain unchanged."""
from app.services.ml_service import MLService


def test_frozen_experiment_identity(loaded_ml_service: MLService):
    assert loaded_ml_service.experiment_id == "with_port"
    assert loaded_ml_service.model_version == "isolation_forest_v1"


def test_frozen_thresholds_untouched(loaded_ml_service: MLService):
    assert (
        loaded_ml_service.KNOWN_OPERATING_POINTS["OP-A"]
        == 0.5219193851693676
    )
    assert (
        loaded_ml_service.KNOWN_OPERATING_POINTS["OP-B"]
        == 0.4878500998020172
    )
    assert loaded_ml_service.active_threshold == 0.5219193851693676


def test_frozen_feature_count(loaded_ml_service: MLService):
    assert loaded_ml_service.model is not None
    assert int(loaded_ml_service.model.n_features_in_) == 60
