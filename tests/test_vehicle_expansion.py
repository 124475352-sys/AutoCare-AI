import pytest
import database

from vehicle_validation import validate_vehicle
from maintenance_data import (
    list_tasks_for_vehicle,
    list_specifications
)


@pytest.fixture
def seeded_database(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database,
        "DB_NAME",
        str(tmp_path / "vehicles.db")
    )

    database.seed_vehicles()


@pytest.mark.parametrize("vehicle", [
    ("Opel", "Astra", 2015, "1.3 CDTI (A13DTE)"),
    ("Audi", "A3", 2016, "1.6 TDI 110"),
    ("Volkswagen", "Golf", 2016, "1.6 TDI 110"),
    ("Ford", "Focus", 2015, "1.6 TDCi"),
    ("Ford", "Fiesta", 2017, "1.25 Petrol")
])
def test_supported_configurations(seeded_database, vehicle):

    assert validate_vehicle(*vehicle) is True

    vehicle_id = database.find_vehicle(*vehicle)[0]

    tasks = list_tasks_for_vehicle(vehicle_id)

    assert len(tasks) == 2

    assert {task["name"] for task in tasks} == {
        "Engine Oil Change",
        "Air Filter Replacement"
    }

    for task in tasks:
        assert list_specifications(
            vehicle_id, task["id"]
        ) == []


def test_no_duplicate_vehicles(seeded_database):

    database.seed_vehicles()

    conn = database.get_connection()

    count = conn.execute(
        "SELECT COUNT(*) FROM vehicles"
    ).fetchone()[0]

    conn.close()

    assert count == 5