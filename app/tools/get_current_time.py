from datetime import datetime

def get_current_time(format: str) -> dict:
    '''
    Fetches the current time based on format provided

    Args:
        format (str): The format for the current time used in strftime(<format>).

    Returns:
        dict: current time in the specified format
    '''
    now = datetime.now()
    cur_time = now.strftime(format)
    return { "current_time": cur_time }
