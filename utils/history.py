
from datetime import datetime


def create_conversation():
    return {
        "id": datetime.now().strftime("%Y%m%d%H%M%S%f"),
        "title": "Nouvelle conversation",
        "messages": []
    }


def add_message(conversation, role, content):
    conversation["messages"].append({
        "role": role,
        "content": content
    })

    if role == "user" and conversation["title"] == "Nouvelle conversation":
        conversation["title"] = content[:35]
        if len(content) > 35:
            conversation["title"] += "..."

    return conversation
