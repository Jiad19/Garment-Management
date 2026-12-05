# Garment Management System

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/hero-light.svg">
  <img alt="Garment Management System - Java OOP Project" src="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/hero-light.svg" width="100%">
</picture>

A **Java Swing desktop application** demonstrating core Object-Oriented Programming concepts through a complete garment inventory and order management system. Built as an academic project showcasing MVC architecture, inheritance, polymorphism, and encapsulation.

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-overview-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-overview-light.svg">
  <img alt="Project Overview" src="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-overview-light.svg" width="100%">
</picture>

## Project Overview

| Aspect | Details |
|:---|:---|
| **Language** | Java 17+ |
| **GUI Framework** | Java Swing |
| **Architecture** | MVC (Model-View-Controller) |
| **Build Tool** | Maven |
| **Design Patterns** | MVC, Factory, Observer, DAO |
| **Academic Context** | OOP Lab Project — Daffodil International University |

This application provides a complete solution for managing garment inventory, processing customer orders, and generating business reports — all through an intuitive desktop interface.

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-features-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-features-light.svg">
  <img alt="Key Features" src="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-features-light.svg" width="100%">
</picture>

## Key Features

<div align="center">

| <img src="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/feature-inventory.svg" width="200" alt="Inventory"> | <img src="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/feature-orders.svg" width="200" alt="Orders"> | <img src="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/feature-reports.svg" width="200" alt="Reports"> | <img src="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/feature-oop.svg" width="200" alt="OOP Concepts"> |
|:---:|:---:|:---:|:---:|
| **Inventory Mgmt**<br>Add, edit, search, filter | **Order Processing**<br>Create, track, fulfill | **Reports & Export**<br>CSV export, statistics | **OOP Demo**<br>Inheritance, Polymorphism |

</div>

- **Garment Management**: Full CRUD operations for garment items (type, size, color, price, stock)
- **Order Processing**: Customer orders with status tracking (pending, processing, shipped, delivered)
- **Inventory Tracking**: Real-time stock levels, low-stock alerts, category filtering
- **Reporting**: Sales reports, inventory summaries, CSV export for external analysis
- **Search & Filter**: Multi-criteria search (type, size, color, price range)
- **Data Persistence**: File-based storage with serialization
- **Input Validation**: Comprehensive validation with user-friendly error messages

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-oop-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-oop-light.svg">
  <img alt="OOP Concepts Demonstrated" src="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-oop-light.svg" width="100%">
</picture>

## OOP Concepts Demonstrated

| Concept | Implementation |
|:---|:---|
| **Encapsulation** | Private fields with public getters/setters, validation in setters |
| **Inheritance** | Base `Garment` class → `Shirt`, `Pants`, `Dress` subclasses |
| **Polymorphism** | `calculatePrice()` overridden in subclasses for type-specific pricing |
| **Abstraction** | Abstract `Garment` class with common behavior |
| **MVC Pattern** | Clear separation: Model (data), View (Swing UI), Controller (logic) |
| **Factory Pattern** | `GarmentFactory` for creating garment instances |
| **DAO Pattern** | Data Access Objects for file persistence |
| **Observer Pattern** | UI updates on data changes |
| **Exception Handling** | Custom exceptions for business logic errors |

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-architecture-light.svg">
  <img alt="System Architecture" src="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-architecture-light.svg" width="100%">
</picture>

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        PRESENTATION LAYER                       │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐             │
│  │ MainWindow  │  │GarmentPanel │  │ OrderPanel  │  ...        │
│  └──────┬──────┘  └──────┬──────┘  └──────┬──────┘             │
└─────────┼────────────────┼────────────────┼────────────────────┘
          ▼                ▼                ▼
┌─────────────────────────────────────────────────────────────────┐
│                        CONTROLLER LAYER                         │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐ │
│  │MainController   │  │GarmentController│  │OrderController  │ │
│  └────────┬────────┘  └────────┬────────┘  └────────┬────────┘ │
└───────────┼────────────────────┼────────────────────┼───────────┘
            ▼                    ▼                    ▼
┌─────────────────────────────────────────────────────────────────┐
│                          MODEL LAYER                            │
│  ┌───────────┐ ┌───────────┐ ┌───────────┐ ┌───────────────┐  │
│  │ Garment   │ │  Order    │ │ Customer  │ │  Inventory    │  │
│  │ (Abstract)│ │           │ │           │ │  Manager      │  │
│  └─────┬─────┘ └─────┬─────┘ └─────┬─────┘ └───────┬───────┘  │
│        ▼           ▼            ▼            ▼            │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              DAO / Persistence Layer                │   │
│  │  FileStorage • Serialization • CSV Export           │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-tech-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-tech-light.svg">
  <img alt="Technology Stack" src="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-tech-light.svg" width="100%">
</picture>

## Technology Stack

| Component | Technology | Version |
|:---|:---|:---|
| **Language** | Java | 17+ |
| **GUI Framework** | Swing | Built-in |
| **Build Tool** | Maven | 3.6+ |
| **Testing** | JUnit | 5.x |
| **Serialization** | Java Serialization | Built-in |
| **CSV Export** | OpenCSV | 5.x |

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-install-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-install-light.svg">
  <img alt="Installation & Usage" src="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-install-light.svg" width="100%">
</picture>

## Installation & Usage

### Prerequisites
- **JDK 17+** installed and `JAVA_HOME` configured
- **Maven 3.6+** for dependency management

### Build & Run

```bash
# 1. Clone repository
git clone https://github.com/Jiad19/Garment-Management.git
cd Garment-Management

# 2. Build with Maven
mvn clean compile

# 3. Run the application
mvn exec:java -Dexec.mainClass="com.garment.Main"

# Or run packaged JAR
mvn package
java -jar target/garment-management-1.0.jar
```

### Manual Compilation (without Maven)

```bash
# Compile
javac -d out $(find src -name "*.java")

# Run
java -cp out com.garment.Main
```

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-structure-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-structure-light.svg">
  <img alt="Project Structure" src="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-structure-light.svg" width="100%">
</picture>

## Project Structure

```
Garment-Management/
├── src/
│   └── main/
│       ├── java/
│       │   └── com/
│       │       └── garment/
│       │           ├── Main.java                 # Application entry point
│       │           ├── model/
│       │           │   ├── Garment.java          # Abstract base class
│       │           │   ├── Shirt.java            # Shirt subclass
│       │           │   ├── Pants.java            # Pants subclass
│       │           │   ├── Dress.java            # Dress subclass
│       │           │   ├── Order.java            # Order model
│       │           │   ├── Customer.java         # Customer model
│       │           │   └── InventoryManager.java # Inventory logic
│       │           ├── view/
│       │           │   ├── MainWindow.java       # Main JFrame
│       │           │   ├── GarmentPanel.java     # Garment management UI
│       │           │   ├── OrderPanel.java       # Order management UI
│       │           │   └── ReportPanel.java      # Reports UI
│       │           ├── controller/
│       │           │   ├── MainController.java   # Main coordinator
│       │           │   ├── GarmentController.java
│       │           │   ├── OrderController.java
│       │           │   └── ReportController.java
│       │           ├── dao/
│       │           │   ├── GarmentDAO.java       # Garment persistence
│       │           │   ├── OrderDAO.java         # Order persistence
│       │           │   └── FileStorage.java      # Serialization utility
│       │           ├── factory/
│       │           │   └── GarmentFactory.java   # Factory pattern
│       │           └── exception/
│       │               ├── GarmentException.java
│       │               └── ValidationException.java
│       └── resources/
│           └── data/                             # Serialized data files
├── pom.xml                                       # Maven configuration
├── .gitignore
├── README.md                                     # This file
└── LICENSE
```

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-screenshots-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-screenshots-light.svg">
  <img alt="Screenshots" src="https://raw.githubusercontent.com/Jiad19/Garment-Management/master/assets/section-screenshots-light.svg" width="100%">
</picture>

## Screenshots

> **Note:** Run the application to see the live UI. Screenshots can be added here by placing PNG files in `assets/screenshots/`.

| Main Window | Garment Management | Order Processing | Reports |
|:---:|:---:|:---:|:---:|
| ![Main](assets/screenshots/main.png) | ![Garments](assets/screenshots/garments.png) | ![Orders](assets/screenshots/orders.png) | ![Reports](assets/screenshots/reports.png) |

---

## Academic Context

This project was developed as part of the **Object-Oriented Programming Lab** course at **Daffodil International University**, demonstrating practical application of OOP principles in a real-world desktop application.

**Learning Outcomes Demonstrated:**
- Design and implement class hierarchies using inheritance and polymorphism
- Apply MVC architecture for separation of concerns
- Implement design patterns (Factory, DAO, Observer)
- Handle file I/O and data persistence
- Build responsive GUI applications with Swing
- Write clean, documented, and maintainable Java code

---

## License

Educational project — Daffodil International University

---

<div align="center">

**Built by [Jiad](https://github.com/Jiad19)** — CSE Graduate, Java Developer

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Jiad19)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/your-profile)
[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:your.email@example.com)

</div>