"""
Vertical Farm Project - Aeroponic Tower Model
RSA - TCH115
Gian Aceves 08/10/2026
"""

# import date and timedelta for harvest date calculations
from datetime import date, timedelta


# Crop class is a data holder for crop presets (lettuce, basil, strawberries, etc.)
# each instance carries its own port yield, grow cycle length, and light minimum.
class Crop:
    """Represents a crop preset for the data, not tower logic."""

    # constructor runs automatically when a new Crop object is created
    def __init__(self, name, days_to_harvest, yield_per_port, min_light_hours):
        # store the crop's name (e.g. "Lettuce")
        self.name = name
        # store how many days from planting to harvest
        self.days_to_harvest = days_to_harvest
        # store how many grams one port produces at harvest
        self.yield_per_port = yield_per_port
        # store the minimum light hours/day needed for full yield
        self.min_light_hours = min_light_hours

    # calculates the expected harvest date given a planting date
    def expected_harvest_date(self, planting_date):
        # add days_to_harvest to the planting date using timedelta
        return planting_date + timedelta(days=self.days_to_harvest)


# AeroTower class represents the physical tower and holds the calculation logic
class AeroTower:
    """Represents an aeroponic tower growing one crop type."""

    # constructor runs automatically when a new AeroTower object is created
    def __init__(self, tower_height, port_spacing, ports_per_level, light_hours, crop):
        # store the total tower height in feet
        self.tower_height = tower_height
        # store the vertical distance between port rings in feet
        self.port_spacing = port_spacing
        # store how many ports wrap around each ring
        self.ports_per_level = ports_per_level
        # store how many hours of light the tower receives per day
        self.light_hours = light_hours
        # store the Crop object this tower is growing
        self.crop = crop

    # calculates how many port rings fit within the tower's height
    def num_levels(self):
        # divide tower height by the spacing between rings, rounding down
        return int(self.tower_height // self.port_spacing)

    # calculates the total number of growing ports across the whole tower
    def total_ports(self):
        # multiply number of levels by ports per level
        return self.num_levels() * self.ports_per_level

    # calculates how many harvest cycles happen in one year
    def cycles_per_year(self):
        # divide days in a year by the crop's days-to-harvest to get cycle count
        return 365 / self.crop.days_to_harvest

    # calculates a yield penalty multiplier if light hours fall short of the crop's minimum
    def light_penalty(self):
        # if statement: light hours is greater than or equal to the crop's minimum requirement
        if self.light_hours >= self.crop.min_light_hours:
            # return full yield multiplier since light requirement is met
            return 1.0
        # otherwise return a reduced multiplier proportional to how much light is missing
        return self.light_hours / self.crop.min_light_hours

    # calculates total projected yield in grams for one year
    def annual_yield(self):
        # multiply total ports by cycles per year, yield per port, and the light penalty
        return self.total_ports() * self.cycles_per_year() * self.crop.yield_per_port * self.light_penalty()


# builds a dictionary of preset Crop objects and lets the user pick one from a menu
def get_crop_choice():
    # dictionary mapping menu numbers (as strings) to Crop objects
    crops = {
        # option 1: lettuce preset values, based on typical tower-port yield research
        "1": Crop(name="Lettuce", days_to_harvest=28, yield_per_port=175, min_light_hours=14),
        # option 2: basil preset values
        "2": Crop(name="Basil", days_to_harvest=28, yield_per_port=60, min_light_hours=12),
        # option 3: strawberries preset values
        "3": Crop(name="Strawberries", days_to_harvest=60, yield_per_port=90, min_light_hours=10),
    }

    # print a blank line then the menu header
    print("\nChoose a crop:")
    # print menu option 1
    print("1. Lettuce")
    # print menu option 2
    print("2. Basil")
    # print menu option 3
    print("3. Strawberries")

    # get the user's typed choice and strip any accidental whitespace
    choice = input("Enter number: ").strip()
    # look up the choice in the dictionary; returns None automatically if it doesn't exist
    return crops.get(choice)


# repeatedly asks for a number until the user enters a valid positive float
def get_positive_float(prompt):
    # loop forever until a valid value is returned
    while True:
        # try block: attempt to convert user input to a float
        try:
            # convert the typed string into a float
            value = float(input(prompt))
            # check if the number is zero or negative, which doesn't make sense for a dimension
            if value <= 0:
                # tell the user why their input was rejected
                print("Please enter a number greater than 0.")
                # skip the return and loop back to ask again
                continue
            # return the valid value and exit the loop
            return value
        # except block: runs if float() failed because the input wasn't a number
        except ValueError:
            # tell the user their input wasn't a number
            print("That's not a valid number, try again.")


# repeatedly asks for a number until the user enters a valid positive whole number
def get_positive_int(prompt):
    # loop forever until a valid value is returned
    while True:
        # try block: attempt to convert user input to an integer
        try:
            # convert the typed string into an integer
            value = int(input(prompt))
            # check if the number is zero or negative, which doesn't make sense for a port count
            if value <= 0:
                # tell the user why their input was rejected
                print("Please enter a whole number greater than 0.")
                # skip the return and loop back to ask again
                continue
            # return the valid value and exit the loop
            return value
        # except block: runs if int() failed because the input wasn't a whole number
        except ValueError:
            # tell the user their input wasn't a valid whole number
            print("That's not a valid whole number, try again.")


# asks the user for a planting date, defaulting to today if left blank
def get_planting_date():
    # loop until a valid date is entered
    while True:
        # prompt for input, mentioning the blank-for-today shortcut
        raw = input(
            "Planting date (MM/DD/YYYY), or press Enter for today: ").strip()
        # check if the user left the input blank
        if raw == "":
            # return today's date as the default
            return date.today()
        # try block: attempt to parse the typed date
        try:
            # split the string into month, day, year parts
            month, day, year = raw.split("/")
            # build a date object from the parsed parts
            return date(int(year), int(month), int(day))
        # except block: runs if splitting or converting failed
        except (ValueError, IndexError):
            # tell the user the format was wrong
            print("Please enter a valid date in MM/DD/YYYY format.")


# gathers all four tower dimension inputs from the user
def get_tower_dimensions():
    # ask for and validate the total tower height in feet
    tower_height = get_positive_float("Tower height (ft): ")
    # ask for and validate the vertical spacing between port rings in feet
    port_spacing = get_positive_float(
        "Spacing between port rings (ft, e.g. 0.5 for 6in): ")
    # ask for and validate how many ports wrap around each ring
    ports_per_level = get_positive_int("Ports per ring level: ")
    # ask for and validate the daily light hours
    light_hours = get_positive_float("Light hours per day: ")
    # return all four values together as a tuple
    return tower_height, port_spacing, ports_per_level, light_hours


# main program loop that ties the crop menu, dimension inputs, and report together
def main():
    # loop forever until the user chooses to stop
    while True:
        # get the user's chosen Crop object
        crop = get_crop_choice()
        # check if the choice was invalid (dictionary lookup returned None)
        if crop is None:
            # tell the user their menu choice was invalid
            print("Invalid choice, try again.")
            # skip the rest of the loop and show the menu again
            continue

        # get the tower's dimensions from the user
        tower_height, port_spacing, ports_per_level, light_hours = get_tower_dimensions()
        # build an AeroTower object using the chosen crop and entered dimensions
        tower = AeroTower(tower_height, port_spacing,
                          ports_per_level, light_hours, crop)

        # get the planting date from the user
        planting_date = get_planting_date()
        # calculate the expected harvest date for this crop
        harvest_date = crop.expected_harvest_date(planting_date)
        # calculate how many days remain from today until harvest
        days_remaining = (harvest_date - date.today()).days

        # print a header for the results, including the crop name
        print(f"\n--- Yield Report for {crop.name} ---")
        # print how many port rings fit in the tower
        print(f"Levels in tower: {tower.num_levels()}")
        # print the total number of growing ports across the tower
        print(f"Total ports: {tower.total_ports()}")
        # print how many harvest cycles occur per year, rounded to 1 decimal
        print(f"Cycles per year: {tower.cycles_per_year():.1f}")
        # print the total annual yield, rounded to the nearest whole gram
        print(f"Annual yield: {tower.annual_yield():.0f} grams")
        # print the expected harvest date, formatted as MM/DD/YYYY
        print(f"Expected harvest date: {harvest_date.strftime('%m/%d/%Y')}")
        # print how many days remain until that harvest date
        print(f"Days remaining until harvest: {days_remaining}\n")

        # ask the user if they want to run another simulation
        again = input("Run another simulation? (y/n): ").strip().lower()
        # check if their answer was anything other than "y"
        if again != "y":
            # print a closing message
            print("Goodbye!")
            # exit the while loop, ending the program
            break


# check if this file is being run directly (not imported as a module)
if __name__ == "__main__":
    # call main() to start the program
    main()
