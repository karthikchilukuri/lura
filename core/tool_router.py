from tools.reminder_tool import set_reminder
from tools.system_toolkit import open_application

class ToolRouter:

    def execute(self, tool, parameters):

        if tool == "reminder_tool":
            return set_reminder(parameters)

        if tool == "system_toolkit":
            return open_application(parameters)

        return "Tool not found"