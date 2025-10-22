from test.resources.locators import CatsLocators
from core.utilitiesApp.CommonFunctions import CommonFunctions

class CatsPage(CommonFunctions):
    def __init__(self, driver):
        super().__init__(driver)

    def open_cats_section(self):
        self.click(CatsLocators.CATS_TAB)

    def select_cat_category(self):
        self.click(CatsLocators.CATS_CATEGORY)

    def get_page_header(self):
        return self.get_text(CatsLocators.PAGE_HEADER)
