from dataclasses import dataclass
from geopy.geocoders import Nominatim
from geopy.distance import geodesic

@dataclass
class Coordinates:
  latitude: float
  longitude: float

  def coordinates(self) -> tuple[float, float]:
    return self.latitude, self.longitude

def get_coordinates(address: str) -> Coordinates | None:
  geolocator = Nominatim(user_agent="distance_calculator")
  location = geolocator.geocode(address)

  if location:
    return Coordinates(latitude=location.latitude, longitude=location.longitude)

def calculate_distance(home: Coordinates, target: Coordinates) -> float | None:
  if home and target:
    distance: float = geodesic(home.coordinates(), target.coordinates()).miles
    return distance
  return None

def get_distance(home: str, target: str) -> float | None:
  home_coordinates: Coordinates = get_coordinates(home)
  target_coordinates: Coordinates = get_coordinates(target)
  if distance:=calculate_distance(home_coordinates, target_coordinates):
    print(f'{home} -> {target}: {distance:.2f} miles')
    return distance
  else:
    print('Failed to calculate distance')
  return calculate_distance(home, target)

def main():
  home_address = "6194 S Rifle St, Aurora CO 80016"
  print(f'Home coordinates for {home_address}: {get_coordinates(home_address)}')

  target_address: str = input('Enter an address: ')
  print('Calculating...')
  get_distance(home_address, target_address)


if __name__ == "__main__":
  main()