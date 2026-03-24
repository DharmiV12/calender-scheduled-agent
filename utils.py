from file_utils import load_data, dumps_data, json_exist
from logger import logger
from datetime import datetime

event_filepath = "D:/DHARMI/Calendar_Scheduling_Agent/events.json"


def event_creation(title: str, time: str, duration_minutes: int):

    data = json_exist(event_filepath)

    print(f"Data from json: {data}\n")

    logger.info("Data loaded from json file")

    event = {
        "title": title,
        "time": time,
        "duration_minutes": duration_minutes
    }

    print(f"Evnet: {event}")

    for e in data["events"]:

        if e["title"] == title and e["time"] == time:
            print(f"On this time {time} event {title} already scheduled\n")
            return f"On this time {time} event {title} already scheduled"
        
        fmt = "%Y-%m-%d %H:%M"

        json_time = e["time"]
        print(f"Json time: {json_time}")

        old_fmt = json_time.replace("T", " ")
        new_fmt = time.replace("T", " ")

        old_time = datetime.strptime(old_fmt, fmt)
        print(f"old time: {old_time}")

        new_time = datetime.strptime(new_fmt, fmt)
        print(f"new time: {new_time}")

        difference = new_time - old_time

        diff_min = (difference.days * 24 * 60) + (difference.seconds/60)

        print(f"Difference in minutes: {diff_min}")
        print(f"Duration minues: {e["duration_minutes"]}")

        if diff_min < e["duration_minutes"]:

            print(f"Overlap happens")

            return f"That time {time} already one event {e["title"]}. Overlap happended"
        
    data["events"].append(dict(event))

    dumps_data(event_filepath, data)

    logger.info("Event added in json file")

    print(f"Event added successfully in calender")

    return data


def event_get(date_str: str):

    data = load_data(event_filepath)

    logger.info("Data loaded from json file")

    dates = []

    for e in data["events"]:

        dates.append(e["time"])

    matched_dates = []

    for d in dates:

        if len(date_str) == 10:

            date = d.split('T')

            print(f"date: {date}\n")

            if date[0] == date_str:

                matched_dates.append(d)

                print(f"Matched event list: {matched_dates}\n")
            
        else:

            if d == date_str:

                matched_dates.append(d)

                print(f"Matched event list: {matched_dates}\n")

    events = []

    if matched_dates:

        for e in data["events"]:

            for d in matched_dates:

                if e["time"] == d:

                    events.append(e)

        print(f"Events: {events}")
        logger.info("Event showed")

        return events
            
    else:

        print(f"Event not found for this time {date_str}")
        logger.info("Event not found")

        return f"No events found for the time {date_str}"


def availabilty_check(time: str, duration_minutes: int):

    data = load_data(event_filepath)

    logger.info("Data loaded from json file")

    dates = []

    for e in data["events"]:

        dates.append(e["time"])

    matched_dates = []

    for d in dates:

        print(f"d of dates: {d}")

        if len(time) == 10:

            date = d.split('T')

            print(f"date: {date}\n")

            if date[0] == time:

                matched_dates.append(d)

                print(f"Matched event list: {matched_dates}\n")
            
        else:

            if d == time:

                matched_dates.append(d)

                print(f"Matched event list: {matched_dates}\n")

    events = []

    if matched_dates:

        for e in data["events"]:

            for d in matched_dates:

                if e["time"] == d:

                    events.append(e)

        print(f"Events: {events}")
        logger.info(f"On this time {time} event is scheduled")

        return events
            
    else:

        overlap_events = []

        for e in data["events"]:

            fmt = "%Y-%m-%d %H:%M"

            json_time = e["time"]
            print(f"Json time: {json_time}")

            old_fmt = json_time.replace("T", " ")
            new_fmt = time.replace("T", " ")

            old_time = datetime.strptime(old_fmt, fmt)
            print(f"old time: {old_time}")

            new_time = datetime.strptime(new_fmt, fmt)
            print(f"new time: {new_time}")

            difference = new_time - old_time

            diff_min = (difference.days * 24 * 60) + (difference.seconds/60)

            print(f"Difference in minutes: {diff_min}")
            print(f"Duration minues: {e["duration_minutes"]}")

            if diff_min < e["duration_minutes"]:

                print(f"Overlap happens")

                overlap_events.append(e)
            
        if overlap_events:

            return overlap_events

        print(f"Free on this time {time}")
        logger.info(f"Time {time} slot is free")

        return f"Free on this time {time}"
    

def event_update(title: str, old_time: str, new_time:str):

    data = load_data(event_filepath)
    
    logger.info("Data loaded from json file")

    title_word = title.split()

    print(f"words of title: {title_word}")

    for e in data["events"]:

        print(f"Event e: {e}")

        if e["time"] == old_time:

            for w in title_word:

                print(f"Words: {w}")

                if w in e["title"]:
                
                    e["time"] = new_time

                    print(f"Updated event: {e}\n")

                    data = dumps_data(event_filepath, data)

                    logger.info("Event also updated in json file")

                    return data
        
    else:

        print(f"The old time {old_time} is not for any events")
        logger.info(f"Time {old_time} is not for any of the events")

        return f"The old time {old_time} is not for any events"