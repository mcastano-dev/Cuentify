import os

# Database connection string - use environment variable or default
DATABASE_CONNECTION_STRING = os.getenv(
    'DATABASE_CONNECTION_STRING',
    'DRIVER={SQL Server};SERVER=localhost;DATABASE=SistemaExtintores;Trusted_Connection=yes;'
)

# Logging level
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')

# Application settings
APP_NAME = 'Sistema Extintores HyM'
APP_VERSION = '1.0.0'

# PDF settings
PDF_COMPANY_NAME = 'HyM Extintores'
PDF_COMPANY_ADDRESS = 'Dirección de la empresa'
PDF_COMPANY_PHONE = 'Teléfono'
PDF_COMPANY_EMAIL = 'email@empresa.com'