'''
Sophie Mangum
IS 303 - A05

Event Planner System

This program models a calendar that stores events.

Inputs:
- Event name
- Event date
- Event location

Processes:
- Event class stores information about an event
- Calendar class stores events, adds events,
  finds events by date, counts events,
  and finds the next upcoming event

Outputs:
- Event information
- Number of events
- Events on a selected date
- Next upcoming event
'''

class Event:
    def __init__(self, name, date, location):
        self.name = name
        self.date = date
        self.location = location

    def __str__(self):
        return f"{self.name} on {self.date} at {self.location}"


class Calendar:
    def __init__(self, calendar_name):
        self.calendar_name = calendar_name
        self.events = []

    def add_event(self, event):
        self.events.append(event)

    def find_events_by_date(self, date):
        matching_events = []

        for event in self.events:
            if event.date == date:
                matching_events.append(event)

        return matching_events

    def count_events(self):
        return len(self.events)

    def next_event(self):
        if len(self.events) == 0:
            return None

        return self.events[0]

    def __str__(self):
        output = f"Calendar: {self.calendar_name}\n"

        for event in self.events:
            output += f"- {event}\n"

        return output


# Main Flow

calendar = Calendar("Sophie's Summer Plans")

calendar.add_event(Event("Taylor Swift Night", "June 10", "BYU"))
calendar.add_event(Event("Beach Trip", "June 15", "Bear Lake"))
calendar.add_event(Event("Family Reunion", "July 4", "Idaho Falls"))

print(calendar)

print(f"Total Events: {calendar.count_events()}")

events = calendar.find_events_by_date("June 15")

print("\nEvents on June 15:")
for event in events:
    print(event)

next_event = calendar.next_event()
print(f"\nNext Event: {next_event}")