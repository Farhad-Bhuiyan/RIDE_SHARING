# Niye Jao – Ride Sharing System

A console-based Ride Sharing System developed using **Python** to practice and implement Object-Oriented Programming (OOP) concepts through a real-world-inspired application.

The project simulates the basic workflow of a ride-sharing platform, where riders can request rides, drivers can accept requests, fares are calculated based on vehicle types, and payments are processed through wallet transactions.

## Overview

**Niye Jao** is a simple ride-sharing simulation designed to demonstrate how different objects interact within an application.

The system is organized into separate modules for user management, ride operations, and vehicle management. It uses object-oriented design principles to represent riders, drivers, vehicles, and rides.

## Features

- **User Management:** Common user attributes and behaviors are managed through a base User class.
- **Rider Management:** Riders can maintain their profiles, update locations, and manage their wallets.
- **Ride Requests:** Riders can request rides by specifying their destination and preferred vehicle type.
- **Driver Matching:** Matches ride requests with available drivers.
- **Ride Acceptance:** Drivers can accept ride requests and start trips.
- **Vehicle Management:** Supports different vehicle types, including cars and bikes.
- **Dynamic Fare Calculation:** Calculates estimated fares based on vehicle-specific rates and travel distance.
- **Wallet Transactions:** Automatically deducts ride fares from the rider's wallet and adds earnings to the driver's wallet.
- **Ride Information:** Displays ride details, including rider, driver, vehicle, locations, and estimated cost.

## OOP Concepts Implemented

This project focuses on applying core Object-Oriented Programming principles in Python.

### 1. Abstraction
Used the `ABC` module and `@abstractmethod` decorator to define a common structure for users through the `User` abstract base class.

### 2. Inheritance
Implemented inheritance to reuse common user properties and methods.

- `Rider` inherits from `User`.
- `Driver` inherits from `User`.
- `Car` inherits from `Vehicle`.
- `Bike` inherits from `Vehicle`.

### 3. Encapsulation
Organized attributes and related methods within classes to keep responsibilities structured and manageable.

### 4. Polymorphism
Implemented method overriding through the `display_profile()` method in the Rider and Driver classes.

### 5. Object Interaction
Designed multiple classes to communicate with each other. For example, Rider interacts with RideMatching, RideMatching interacts with Driver, and Ride manages the fare and payment process.

## Project Structure

```text
RIDE_SHARING/
│
├── main.py       # Application entry point
├── users.py      # User, Rider, and Driver classes
├── ride.py       # Ride, RideRequest, RideMatching,
│                 # and RideSharing classes
├── vehicle.py    # Vehicle, Car, and Bike classes
│
└── README.md
```

## Technologies Used

- **Programming Language:** Python
- **Programming Paradigm:** Object-Oriented Programming
- **Python Modules:** abc, datetime
- **Development Environment:** Visual Studio Code
- **Version Control:** Git and GitHub

## Fare Calculation

The system currently uses a predefined travel distance of 10 km and calculates the estimated fare according to the selected vehicle type.

| Vehicle Type | Fare per KM | Estimated Fare |
|---|---:|---:|
| Car | 30 | 300 |
| Bike | 20 | 200 |
| CNG | 25 | 250 |

*Note: CNG is included in the fare calculation configuration but is not yet implemented in the vehicle-matching logic.*

## How to Run

### Prerequisites

- Python 3.x
- Visual Studio Code or any Python-supported IDE

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/Farhad-Bhuiyan/RIDE_SHARING.git
```

**2. Navigate to the project directory**

```bash
cd RIDE_SHARING
```

**3. Run the application**

```bash
python main.py
```

## Future Improvements

Some planned improvements for this project include:

- Implement intelligent driver matching based on driver location and availability.
- Add support for CNG and additional vehicle categories.
- Introduce actual distance-based fare calculation.
- Implement driver availability and ride status management.
- Add wallet balance validation before confirming a ride.
- Maintain ride history for riders and drivers.
- Implement exception handling and input validation.
- Integrate a database for persistent data storage.

## Learning Objectives

The primary objective of this project was to strengthen my understanding of Python Object-Oriented Programming through practical implementation.

Building this project helped me understand how abstraction, inheritance, encapsulation, and polymorphism work together in a real-world-inspired application.

It also improved my understanding of modular programming, class relationships, object communication, and basic business logic implementation.

---

**Project Type:** OOP Practice Project

**Author:** [Farhad Bhuiyan](https://github.com/Farhad-Bhuiyan)

**GitHub:** [Farhad-Bhuiyan](https://github.com/Farhad-Bhuiyan)