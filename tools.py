from langchain.tools import tool
from fastapi import HTTPException
from utils import *
from logger import logger

@tool
def create_event(title: str, time: str, duration_minutes: int = 60) -> str:
    """Create a new calendar event.
    
    From the query identify below things:
        1) TITLE: event_name
        2) TIME: date and time of event
        3) DURATION_MINUTES: time duration of event (In how many times event will be complete)

    For TIME: 
        - Time or date is given in whatever format in query consider in this format: ISO datetime — YYYY-MM-DDTHH:MM
        - Check the date is valid or not, if not valid then give response like "Enter a valid date"

    For DURATION_MINUTES:
        - This parameter is optional
        - If completion duration of event is given then consider that in minutes, otherwise set as 60(By Default)

    """

    try:

        logger.info("Create Event tool callled...")

        print("Create Event tool callled...\n")

        print(f"Event deatils: \nTitle: {title}\n Time: {time}\n duration_minutes: {duration_minutes}\n")

        data = event_creation(title, time, duration_minutes)

        logger.info("Create event tool gave resposne successfuly")

        return data
    
    except Exception as e:
        print(f"Facing error in event creation, Error: {str(e)}")
        logger.exception("Facing error in event creation")
        return HTTPException(status_code=500, detail=f"Error: {e}")



@tool
def get_events(date_str: str) -> str:
    """Show events of dates which user asked.

    From the query identify the date or time to get the events.

    If in query only date is given:
        - Consider the date in this format: YYYY-MM-DD

    If both time and date are given:
        - Consider that date and time in ISO datetime format - YYYY-MM-DDTHH:MM  
    
    - Insted of time or date, sometimes user also can say yeterday, day before yesterday
    - Also can say last moday or last to second monday or any of day in any words
    
    - For each date call one time tool
    - if multiple dates are there then call one by one for each date and at last show all the events together

    Give all the events with all the details and in proper format.
    
    """

    try:

        logger.info("Get events tool called...")

        print("Get events tool called...\n")

        print(f"Date to show events: {date_str}\n")

        data = event_get(date_str)

        logger.info("Get event tool gave resposne successfuly")

        return data
            
    except Exception as e:
        print(f"Facing error to get events, Error: {str(e)}")
        logger.exception("Facing error to get events")
        return HTTPException(status_code=500, detail=f"Error: {e}")
            

@tool
def check_availability(time: str, duration_minutes: int = 60) -> str:
    """
    Check the availabilty on given time.

    From the query identify below parameters:
        1) time: On this time or date is there any events or this time slot is free 
                If in query only date is given:
                    - Consider the date in this format: YYYY-MM-DD

                If both time and date are given:
                    - Consider that date and time in ISO datetime format - YYYY-MM-DDTHH:
        
        2) duration_minutes: the duration of how long slot must stay free, if not in query(set by default 60)

    Check given time slot is free or not.
        - If time slot is not free return False, and with that also return which time slot is free
        - If time slot is free then return True, and with that you can give response like "you can create event in this time slot, this slot is free"
        - Also tell how many times slot must stay free 
    
    """

    try:

        print("Check availability tool called...\n")

        print(f"Time: {time} \n duration minutes: {duration_minutes}\n")

        data = availabilty_check(time, duration_minutes)

        logger.info("Check availability tool gave resposne successfuly")

        return data
            
    except Exception as e:
        print(f"Facing error in check availability, Error: {str(e)}")
        logger.exception("Facing error in check availability")
        return HTTPException(status_code=500, detail=f"Error: {e}")



@tool
def update_event(title: str, old_time: str, new_time: str) -> str:
    """ 
    Update or shift the time schedule of existing event.

    From the query identify below parameter:
        1) old_time: which is already scheduled, if not given then find the event and consider that time
        2) new_time: That we have to set 
        3) title: event name, that is optional if not provided then based on time update the time, otherwise check the event name with time

    To update the time follow below steps:
        - First call the check_availability tool, and for that take paramter new_time
        - To check the new_time slot is available or not
        - If Check_availability tool give response that time slot is free
        - Then update the time slot, otherwise return "new_time slot is not available.
        - And update the time slot if time and title name both matched then update  

        - Check on date which is given if on that day there is not any event on that time then return "event not found on that day"
          Do not update other event's time slot 
    
    """

    try:

        logger.info("Update event tool called...")
    
        print("Update event tool called...\n")

        print(f"Title: {title} \nOld time: {old_time} \nNew time: {new_time}\n")

        data = event_update(title, old_time, new_time)

        logger.info("Update the event tool gave resposne successfuly")

        return data            
            
    except Exception as e:
        print(f"Facing error in update the event, Error: {str(e)}")
        logger.exception("Facing error in update the event")
        return HTTPException(status_code=500, detail=f"Error: {e}")


tools = [create_event, get_events, check_availability, update_event]