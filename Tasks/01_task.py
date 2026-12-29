# 1. Extract the user's name.
# 2. Extract the tools list.
# 3. Print the second tool.


response = {
    "status": "success",
    "data": {
        "user": {
            "name": "Harsh",
            "tools": ["Python", "LangGraph", "FastAPI"]
        }
    }
}


user_name = response["data"]["user"]["name"]
tools_list = response["data"]["user"]["tools"]

print(tools_list[1])




