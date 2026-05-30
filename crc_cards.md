CLASS: Event
RESPONSIBILITIES                    | COLLABORATORS
------------------------------------|-------------
Knows event name                    |
Knows date                          |
Knows location                      |
Can display event information       |

CLASS: Calendar
RESPONSIBILITIES                    | COLLABORATORS
------------------------------------|-------------
Knows calendar name                 |
Stores events in a list             | Event
Can add an event                    | Event
Can find events by date             | Event
Can count total events              | Event
Can find next event                 | Event
Can display all events              | Event