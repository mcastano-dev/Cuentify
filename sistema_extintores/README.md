# Sistema Extintores HyM

A professional desktop business application for managing fire extinguisher maintenance, built with Python, PySide6, and SQL Server.

## Architecture

- **Entities**: Data models using dataclasses
- **DAL**: Data Access Layer with Repository pattern
- **BLL**: Business Logic Layer with validation
- **UI**: Desktop GUI with MDI interface using PySide6

## Features

- Client and product management
- Extinguisher tracking with maintenance and inspections
- Client-specific pricing for products
- Invoice generation with PDF export
- User authentication and role-based access
- Reports and data export to Excel

## Setup Instructions

1. **Clone or create the project structure** as provided.

2. **Set up virtual environment**:
   ```
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```

4. **Database Setup**:
   - Create a SQL Server database named 'SistemaExtintores'
   - Run the `database_schema.sql` script to create tables

5. **Configuration**:
   - Update `config/settings.py` with your database connection string

6. **Run the application**:
   ```
   python main.py
   ```

## Project Structure

```
sistema_extintores/
├── entities/          # Data models
├── dal/               # Data Access Layer
│   ├── repositories/  # Repository classes
├── bll/               # Business Logic Layer
│   ├── services/      # Service classes
├── ui/                # User Interface
│   ├── forms/         # Form classes
├── config/            # Configuration files
├── utils/             # Utility functions
├── main.py            # Entry point
├── requirements.txt   # Dependencies
└── database_schema.sql # Database schema
```

## Development Notes

- All entities use dataclasses with validation in `__post_init__`
- DAL uses pyodbc for SQL Server connection
- UI is built with PySide6 MDI interface
- Business logic includes validation and error handling
- Logging is configured throughout the application

## Next Steps

- Implement remaining repositories and services following the established patterns
- Complete UI forms with full CRUD operations
- Add authentication and authorization
- Implement invoice generation and PDF export
- Add reporting and export features

This provides a solid foundation for the complete application. The remaining components can be implemented following the same patterns and architecture.