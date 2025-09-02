from dataclasses import dataclass
from datetime import datetime as dt

@dataclass
class Weather:
  date: dt
  details: dict
  temp: str
  weather: list[dict]
  description: str | None

  def __str__(self):
    return f"Weather on {self.date}: {self.temp}°C, {self.details.get('description', '')}"

