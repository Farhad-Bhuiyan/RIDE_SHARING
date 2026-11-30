from ride import Ride, RideMatching, RideRequest, RideSharing
from users import Raider, Driver

niye_jao = RideSharing("Niye Jao")
rahim = Raider("Rahim Uddin", "rahim@gmail.com", 1234, 1200,"Mohakhali")
niye_jao.add_rider(rahim)
kolimuddin = Driver("Kolim Uddin", "kolim@gmail.com", 1256, "Gulsan")
niye_jao.add_driver(kolimuddin)
rahim.request_ride(niye_jao, "Uttora", "car")

kolimuddin.reach_destination(rahim.current_ride)
rahim.show_current_ride()
print(niye_jao)