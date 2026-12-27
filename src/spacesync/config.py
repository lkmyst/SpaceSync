import os


class AppConfig:
    pass


class DevelopmentConfig(AppConfig):
    SECRET_KEY = "dev-secret-key"
    TESTING = False


class ProductionConfig(AppConfig):
    SECRET_KEY = os.environ["SECRET_KEY"]   # TODO: Not implemented
    TESTING = False


class TestingConfig(AppConfig):
    SECRET_KEY = "test-secret-key"
    TESTING = True
