import configparser

config = configparser.ConfigParser()

config.read('./settings.py')

# Get values from the configuration file
def get_config(key) :
    return config.get('Config', key)