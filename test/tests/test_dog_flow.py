import pytest
from test.pages.dogs_page import DogsPage

@pytest.mark.usefixtures("appium_driver")
class TestDogsFlow:

    def test_open_dogs_section(self, appium_driver):
        dogs = DogsPage(appium_driver)
        dogs.open_dogs_section()
        assert "Dogs" in dogs.get_page_header()

    def test_select_dog_category(self, appium_driver):
        dogs = DogsPage(appium_driver)
        dogs.open_dogs_section()
        dogs.select_dog_category()
        assert "Dog Category" in dogs.get_page_header()
