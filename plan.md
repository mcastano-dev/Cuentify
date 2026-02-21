# Sistema Extintores HyM - Project Plan

## Overview
This is a professional desktop business application for managing fire extinguisher maintenance, including clients, extinguishers, inspections, maintenance, and billing with client-specific pricing.

**Technology Stack:**
- Python with PySide6 for GUI
- SQL Server for database
- pyodbc for database connection
- Layered architecture: Entities, DAL, BLL, UI

## Architecture Diagram

```mermaid
graph TD
    A[UI Layer - PySide6 MDI Interface] --> B[BLL - Business Logic Layer]
    B --> C[DAL - Data Access Layer]
    C --> D[SQL Server Database]
    B --> E[Entities/Models]
    A --> F[Configuration & Logging]
    B --> F
    C --> F
```

## Database Schema
Tables as specified in requirements:
- CLIENTES
- PRODUCTOS
- CLIENTE_PRECIOS
- EXTINTORES
- MANTENIMIENTO
- INSPECCIONES
- FACTURAS
- DETALLE_FACTURA
- USERS
- USER_ACTIONS

## Project Structure
```
sistema_extintores/
├── entities/
│   ├── __init__.py
│   ├── cliente.py
│   ├── producto.py
│   └── ...
├── dal/
│   ├── __init__.py
│   ├── repositories/
│   │   ├── cliente_repository.py
│   │   └── ...
│   └── database.py
├── bll/
│   ├── __init__.py
│   ├── services/
│   │   ├── cliente_service.py
│   │   └── ...
│   └── validators.py
├── ui/
│   ├── __init__.py
│   ├── forms/
│   │   ├── login_form.py
│   │   ├── client_form.py
│   │   └── ...
│   ├── mdi_main.py
│   └── resources/
├── config/
│   ├── settings.py
│   └── logging_config.py
├── utils/
│   ├── pdf_generator.py
│   └── excel_exporter.py
├── main.py
├── requirements.txt
└── README.md
```

## Key Features
- MDI interface with menu bar and status bar
- CRUD operations for all entities
- Client-specific pricing
- Invoice generation with transactions
- User authentication and role-based access
- Reports and data export
- PDF invoice generation
- Search and filtering

## Implementation Notes
- Use dataclasses for entities
- Repository pattern in DAL
- Validation in BLL
- Global exception handling
- Environment-based configuration
- Logging throughout