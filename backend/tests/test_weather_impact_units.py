"""
The temperature-impact chart on the Analytics page must follow the
`temperature_unit` setting. Weather is stored in °F, so a metric install bins
the same rows in °C.
"""

from datetime import date, timedelta

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import app.db.models.detection  # noqa: F401  (register every table on Base)
import app.db.models.detection_day_verification  # noqa: F401
import app.db.models.image_cache  # noqa: F401
import app.db.models.log  # noqa: F401
import app.db.models.notification  # noqa: F401
import app.db.models.taxonomy_translation  # noqa: F401
from app.db.base import Base
from app.db.models.rollup import DetectionRollup
from app.db.models.setting import Setting
from app.db.models.species import Species
from app.db.models.station import Station
from app.db.models.weather import Weather
from app.repositories.analytics import (
    AnalyticsRepository,
    TEMP_BIN_EDGES_C,
    TEMP_BIN_EDGES_F,
    _temperature_bin_labels,
)

# (days ago, average temperature in °F, detections that day)
DAYS = [
    (1, 14.0, 10),  # -10.0 °C
    (2, 41.0, 20),  # 5.0 °C
    (3, 50.0, 30),  # 10.0 °C
    (4, 68.0, 40),  # 20.0 °C
    (5, 95.0, 50),  # 35.0 °C
]


@pytest.fixture
def db():
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)()
    session.add(Station(id=1, station_id=19701, name="Holt"))
    session.add(Species(id=1, scientific_name="Erithacus rubecula", common_name="European Robin"))
    for ago, temp_f, count in DAYS:
        day = date.today() - timedelta(days=ago)
        session.add(Weather(station_id=1, weather_date=day, latitude=0, longitude=0, temp_avg=temp_f))
        session.add(DetectionRollup(
            station_id=1, species_id=1, detection_date=day, hour=8,
            cnt_all=count, cnt_50=count, cnt_55=count, cnt_60=count, cnt_65=count,
            cnt_70=count, cnt_75=count, cnt_80=count, cnt_85=count, cnt_90=count,
            cnt_95=count, conf_sum=count * 0.9, conf_max=0.9,
        ))
    session.commit()
    yield session
    session.close()


def _bins(db):
    rows = AnalyticsRepository(db).get_weather_impact_data(analysis_type="temperature")
    return {r["temperature_bin"]: r["total_detections"] for r in rows}


def test_fahrenheit_by_default(db):
    assert _bins(db) == {"0-20°F": 10, "32-50°F": 20, "50-60°F": 30, "60-70°F": 40, "> 90°F": 50}


def test_celsius_when_metric(db):
    db.add(Setting(key="temperature_unit", value="metric", data_type="str"))
    db.commit()
    assert _bins(db) == {"-10 to 0°C": 10, "5-10°C": 20, "10-15°C": 30, "20-25°C": 40, "> 30°C": 50}


def test_imperial_setting_is_fahrenheit(db):
    db.add(Setting(key="temperature_unit", value="imperial", data_type="str"))
    db.commit()
    assert all(label.endswith("°F") for label in _bins(db))


def test_fahrenheit_labels_unchanged():
    assert _temperature_bin_labels(TEMP_BIN_EDGES_F, "°F") == [
        "< 0°F", "0-20°F", "20-32°F", "32-50°F", "50-60°F",
        "60-70°F", "70-80°F", "80-90°F", "> 90°F",
    ]


def test_celsius_labels():
    assert _temperature_bin_labels(TEMP_BIN_EDGES_C, "°C") == [
        "< -10°C", "-10 to 0°C", "0-5°C", "5-10°C", "10-15°C",
        "15-20°C", "20-25°C", "25-30°C", "> 30°C",
    ]
