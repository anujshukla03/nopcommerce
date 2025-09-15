import configparser
import os

config = configparser.RawConfigParser()

# Build absolute path to config.ini
config_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Configuration", "config.ini")
config.read(config_path)

print("Config being read from:", os.path.abspath(config_path))  # Debug
print("Sections found:", config.sections())

class ReadConfig:
    @staticmethod
    def getAppURL():
        return config.get('common info', 'baseURL')
    
    @staticmethod
    def getUserEmail():
        return config.get('common info', 'username')
    
    @staticmethod
    def getUserPassword():
        return config.get('common info', 'password')
