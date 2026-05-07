import copy

import pytest
from fastapi.testclient import TestClient

from src.app import app, activities


BASELINE_ACTIVITIES = copy.deepcopy(activities)


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture(autouse=True)
def reset_activities():
    activities.clear()
    activities.update(copy.deepcopy(BASELINE_ACTIVITIES))
    yield