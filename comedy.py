'''
import json
 
# Available Tools
def get_current_time():
    return "10:30 AM"
 
def get_weather(city):
    return f"Weather in {city}: 32°C"
 
# Tool Registry
tools = {
    "get_current_time": get_current_time,
    "get_weather": get_weather
}
 
# Simulated AI Response
agent_response = '''
{
    "tool":"get_wether",
    "args":{
        "city":"Chennai"
    }
}
'''
 
try:
    tool_call = json.loads(agent_response)
 
    tool_name = tool_call["tool"]
    args = tool_call["arg"]
 
    print(f"Calling Tool: {tool_name}")
 
    result = tools[tool_name](args)
 
    print("Result:", result)
 
except Exception as e:
    print("Error:", e)
'''



import json

# Available Tools
def get_current_time():
    return "10:30 AM"

def get_weather(city):
    return f"Weather in {city}: 32°C"

# Tool Registry
tools = {
    "get_current_time": get_current_time,
    "get_weather": get_weather
}

# Simulated AI Response
agent_response = '''
{
    "tool":"get_weather",
    "args":{
        "city":"Chennai"
    }
}
'''

try:
    tool_call = json.loads(agent_response)

    tool_name = tool_call["tool"]
    args = tool_call["args"]

    print(f"Calling Tool: {tool_name}")

    result = tools[tool_name](**args)

    print("Result:", result)

except Exception as e:
    print("Error:", e)
