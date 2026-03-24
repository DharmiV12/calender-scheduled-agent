import json
import os
from logger import logger

event_filepath = "D:/DHARMI/Calendar_Scheduling_Agent/events.json"


def dumps_data(filepath, data):

    logger.info("To add the data json dump funcion called...")

    json_str = json.dumps(data, indent=4)

    with open(filepath, "w") as f:
        f.write(json_str)


def load_data(filepath):

    logger.info("To load the data json load function called...")

    with open(filepath, "r") as f:
        
        data = json.load(f)

        return data


def json_exist(filepath):

    logger.info("To check the json file exist or not json exist function callled...")

    events_data = {
        "events": []
    }

    if not os.path.exists(filepath):

        logger.info("Json file is not exist")

        print("file not exist\n")

        add = dumps_data(filepath, events_data)

        data = load_data(filepath)

        logger.info("Json file created")

        return data
        
    else:

        logger.info("Json file exist")

        print("file exist")

        file_size = os.path.getsize(filepath)

        print(file_size)
        
        if file_size == 0:

            print('File is empty\n')

            add = dumps_data(filepath, events_data)

            data = load_data(filepath)

            return data

        else:

            print("File is not empty\n")

            data = load_data(filepath)

            return data
