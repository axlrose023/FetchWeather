from sqlalchemy.ext.asyncio import async_sessionmaker

from app.repository.weather.weather_repo import WeatherRepository


class DatabaseRepository:
    def __init__(
        self,
        weather: WeatherRepository,
    ) -> None:
        self.weather = weather

    @classmethod
    def create(
        cls, session_maker: async_sessionmaker | None = None
    ) -> "DatabaseRepository":
        if session_maker:
            return cls(
                weather=WeatherRepository(session_maker=session_maker),
            )
        return None
