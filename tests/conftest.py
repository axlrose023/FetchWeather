import sys
from pathlib import Path

project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from tests.fixtures.core.client import client
from tests.fixtures.core.config import test_config
from tests.fixtures.core.database import event_loop, test_db
from tests.fixtures.weather.data import sample_weather_data
