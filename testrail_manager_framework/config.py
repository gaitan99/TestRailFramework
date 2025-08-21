import os
from dotenv import load_dotenv

load_dotenv()

username = os.getenv('TESTRAIL_USER')
password = os.getenv('TESTRAIL_PASS')


def get_username():
    return username


def get_password():
    return password
