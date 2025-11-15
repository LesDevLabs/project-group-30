from models.field import Field
from datetime import datetime


from models.field import Field
from datetime import datetime


class Birthday(Field):
    # DD.MM.YYYY format
    def __init__(self, value):
        try:
            # Convert input string to a date object
            parsed_date = datetime.strptime(value, "%d.%m.%Y").date()
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")

        # Check if the date is in the future
        today = datetime.today().date()
        if parsed_date > today:
            raise ValueError("Birthday cannot be in the future")

        # Save the valid date
        self.value = parsed_date

    def __str__(self):
        return self.value.strftime("%d.%m.%Y")