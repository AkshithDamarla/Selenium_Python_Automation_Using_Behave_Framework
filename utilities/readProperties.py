import configparser
import os

config = configparser.RawConfigParser()
# Path logic to find the file from anywhere in the project
path = os.path.join(os.path.dirname(__file__), '..', 'configurations', 'config.ini')
config.read(path)


class ReadConfig:
    @staticmethod
    def getApplicationURL():
        return config.get('common info', 'baseURL')

    @staticmethod
    def getBrowser():
        return config.get('common info', 'browser')
