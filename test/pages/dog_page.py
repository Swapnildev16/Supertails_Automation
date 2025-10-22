from test.resources.locators import DogsLocators
from core.utilitiesApp.CommonFunctions import CommonFunctions

class DogsPage(CommonFunctions):
    def __init__(self, driver):
        super().__init__(driver)

    def open_dogs_section(self):
        self.click(DogsLocators.DOGS_TAB)

    def select_dog_category(self):
        self.click(DogsLocators.DOGS_CATEGORY)

    def get_page_header(self):
        return self.get_text(DogsLocators.PAGE_HEADER)
