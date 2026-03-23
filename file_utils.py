import json
import os

event_filepath = "D:/DHARMI/Calendar_Scheduling_Agent/events.json"


def dumps_data(filepath, data):

    json_str = json.dumps(data, indent=4)

    with open(filepath, "w") as f:
        f.write(json_str)


def load_data(filepath):

    with open(filepath, "r") as f:
        
        data = json.load(f)

        print(f"Data: {data}\n")

        print(f"Type of data: {type(data)}\n")

        return data


def json_exist(filepath):

    events_data = {
        "events": []
    }

    if not os.path.exists(filepath):

        print("file not exist\n")

        add = dumps_data(filepath, events_data)

        data = load_data(filepath)

        return data
        
    else:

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
