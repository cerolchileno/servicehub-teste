from app.domain.priority import PriorityStrategyFactory

def test_high_priority_when_urgency_is_alta():
    assert PriorityStrategyFactory.create("alta").calculate() == "high"

def test_default_priority_when_urgency_unknown():
    assert PriorityStrategyFactory.create("qualquer").calculate() == "normal"
