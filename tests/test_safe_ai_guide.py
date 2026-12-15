import pytest
from ai_guide import SafeAIGuide


class SuccessfulProvider:
    def generate_guide(self, vehicle, task, specifications):
        return "Maintenance guidance generated successfully."


class FailingProvider:
    def generate_guide(self, vehicle, task, specifications):
        raise ConnectionError("AI service unavailable")


class TimeoutProvider:
    def generate_guide(self, vehicle, task, specifications):
        raise TimeoutError("AI request timed out")


class EmptyProvider:
    def generate_guide(self, vehicle, task, specifications):
        return ""


def test_successful_ai_response():
    guide = SafeAIGuide(SuccessfulProvider())
    result = guide.generate_guide({}, {}, [])

    assert result == "Maintenance guidance generated successfully."


def test_ai_connection_failure():
    guide = SafeAIGuide(FailingProvider())
    result = guide.generate_guide({}, {}, [])

    assert "temporarily unavailable" in result


def test_ai_timeout():
    guide = SafeAIGuide(TimeoutProvider())
    result = guide.generate_guide({}, {}, [])

    assert "temporarily unavailable" in result


def test_empty_ai_response():
    guide = SafeAIGuide(EmptyProvider())
    result = guide.generate_guide({}, {}, [])

    assert "temporarily unavailable" in result


def test_fallback_safety_warning():
    guide = SafeAIGuide(FailingProvider())
    result = guide.generate_guide({}, {}, [])

    assert "qualified mechanic" in result
    assert "verified maintenance" in result

def test_unverified_technical_value():

    class UnsafeProvider:
        def generate_guide(self, vehicle, task, specifications):
            return "Use 5 litres of engine oil."

    guide = SafeAIGuide(UnsafeProvider())
    result = guide.generate_guide({}, {}, [])

    assert "temporarily unavailable" in result