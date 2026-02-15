import yaml
import os

class LocatorReader:

    @staticmethod
    def load(page_name):
        # Build path to YAML file
        file_path = os.path.join("locators", f"{page_name}.yaml")

        # Read YAML file
        with open(file_path, "r") as file:
            return yaml.safe_load(file)

    @staticmethod
    def get_locator(page_name,locator_name):
        locators = LocatorReader.load(page_name)
        if locator_name not in locators:
            raise KeyError(f"Locator: {locator_name} not found")
        return locators[locator_name]