class TaskPlanner:

    def plan(self, intent, entities):

        if intent == "set_alarm":

            return {
                "tool": "reminder_tool",
                "parameters": entities
            }

        if intent == "open_app":

            return {
                "tool": "system_toolkit",
                "parameters": entities
            }

        if intent == "search_web":

            return {
                "tool": "web_search",
                "parameters": entities
            }

        return {
            "tool": None,
            "parameters": {}
        }