from langchain.tools import tool
from file_utils import json_exist, load_data, dumps_data
from fastapi import HTTPException
import logging

logging.basicConfig(
        filename='claender.log', 
        filemode='a', 
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )


event_filepath = "D:/DHARMI/Calendar_Scheduling_Agent/events.json"

@tool
def create_event(title: str, time: str, duration_minutes: int) -> str:
    """Create a new calendar event.
    
    From the query identify below things:
        1) TITLE: event_name
        2) TIME: date and time of event
        3) DURATION_MINUTES: time duration of event (In how many times event will be complete)

    For TIME: 
        - Time or date is given in whatever format in query consider in this format: ISO datetime — YYYY-MM-DDTHH:MM

    For DURATION_MINUTES:
        - This parameter is optional
        - If completion duration of event is given then consider that in minutes, otherwise set as 60(By Default)

    """

    try:

        logging.info("Create Event tool callled...")

        print("Create Event tool callled...\n")

        print(f"Event deatils: \nTitle: {title}\n Time: {time}\n duration_minutes: {duration_minutes}\n")

        data = json_exist(event_filepath)

        print(f"Data from json: {data}\n")

        logging.info("Data loaded from json file")

        event = {
            "title": title,
            "time": time,
            "duration minutes": duration_minutes
        }

        print(f"Evnet: {event}")

        for e in data["events"]:

            if e["title"] == title:
                print(f"This event {title} is alrady scheduled")
                return f"Event {title} is already scheduled"

        data["events"].append(dict(event))

        all_data = dumps_data(event_filepath, data)

        print(f"All data is: {all_data}")

        print(f"Event added successfully in calender")

        logging.info("Event added successfully in calender")

        return data
    
    except Exception as e:
        print(f"Facing error in event creation, Error: {str(e)}")
        return HTTPException(status_code=500, detail=f"Error: {e}")



@tool
def get_events(date_str: str) -> str:
    """Show events which asked user.

    From the query identify the date or time to get the events.
    
    Follow this format ISO datetime — YYYY-MM-DDTHH:MM for below:
        - If "date_str" is given for starting date and not given end till in query then consider TODAY as end date
        - Otherwise identify date or time from query 
        - Insted of time or date, sometimes user also can say yeterday, day before yesterday
        - Also can say last moday or last to second monday or any of day in any words

    Give all the events from starting to till date and time
    
    """

    try:

        print("Get events tool called...")

        print(f"Date to show events: {date_str}")

        data = load_data(event_filepath)

        for e in data["events"]:

            if e["time"] == date_str:

                print(f"Matched event: {e}")

                return e
            
            else:

                print(f"Event not found for this time {date_str}")

                return f"No events found for the time {date_str}"
            
    except Exception as e:
        print(f"Facing error to get events, Error: {str(e)}")
        return HTTPException(status_code=500, detail=f"Error: {e}")
            


@tool
def check_availability(time: str, duration_minutes: int) -> str:
    """
    Check the availabilty on given time.

    From the query identify below parameters:
        1) time: On this time is there any events or this time slot is free 
                - Consider time as ISO datetime format.

        2) duration_minutes: the duration of how long slot must stay free, if not in query(set by default 60)

    Check given time slot is free or not.
        - If time slot is not free return False, and with that also return whihc time slot is free
        - If time slot is free then return True, and with that you can give response like "you can create event in this time slot, this slot is free"
        - Also tell how many times slot must stay free 
    
    """

    try:

        print("Check availability tool called...")

        print(f"Time: {time} \n duration minutes: {duration_minutes}\n")

        data = load_data(event_filepath)

        for e in data["events"]:

            if e["time"] == time:

                print(f"For time {time} no availabilty")

                return False
            
        else:

            print(f"Time {time} is free")

            return True
            
    except Exception as e:
        print(f"Facing error in check availability, Error: {str(e)}")
        return HTTPException(status_code=500, detail=f"Error: {e}")



@tool
def update_event(old_time: str, new_time: str) -> str:
    """ 
    Update the time of existing event.

    From the query identify below parameter:
        1) old_time: which is already scheduled
        2) new_time: That we have to set 

    Identify old_time and new_time from the query    
    
    """

    try:
    
        print("Update event tool called...\n")

        print(f"Old time: {old_time} \n New time: {new_time}\n")

        data = load_data(event_filepath)

        for e in data["events"]:

            print(f"Event e: {e}")

            if e["time"] == old_time:
                e["time"] = new_time

                print(f"Updated event: {e}\n")

                all_data = dumps_data(event_filepath, data)

                return data
            
        else:

            print(f"The old time {old_time} is not for any events")

            return f"The old time {old_time} is not for any events"
            
            
    except Exception as e:
        print(f"Facing error in update the event, Error: {str(e)}")
        return HTTPException(status_code=500, detail=f"Error: {e}")


tools = [create_event, get_events, check_availability, update_event]