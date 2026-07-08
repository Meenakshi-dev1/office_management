class Config:
    SECRET_KEY = "office_management_secret_key"

    SQLALCHEMY_DATABASE_URI = "sqlite:///office.db"

    SQLALCHEMY_TRACK_MODIFICATIONS = False