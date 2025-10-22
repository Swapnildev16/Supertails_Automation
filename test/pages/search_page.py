from test.resources.locators import SearchPageLocators
from core.utilitiesApp.CommonFunctions import CommonFunctions
import allure

class SearchPage(CommonFunctions):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    @allure.step("Tap search bar")
    def tap_search_bar(self):
        self.click_element(SearchPageLocators.SEARCH_BAR)

    @allure.step("Enter search text: {text}")
    def enter_search_text(self, text):
        self.send_keys(SearchPageLocators.SEARCH_INPUT, text)

    @allure.step("Select first search result")
    def select_first_result(self):
        self.click_element(SearchPageLocators.SEARCH_RESULT_ITEM)

    @allure.step("Get search results")
    def get_results(self):
        return self.get_elements(SearchPageLocators.SEARCH_RESULT_ITEM)

    @allure.step("Check if no results message is displayed")
    def is_no_results_displayed(self):
        return self.is_element_present(SearchPageLocators.NO_RESULTS)

    @allure.step("Get search suggestions")
    def get_suggestions(self):
        return self.get_elements(SearchPageLocators.SUGGESTION_ITEM)

    @allure.step("Clear search")
    def clear_search(self):
        self.click_element(SearchPageLocators.CLEAR_BUTTON)

    @allure.step("Debug search elements")
    def debug_search_elements(self):
        """Debug method to see what search elements are available"""
        debug_info = []
        
        # Check EditText elements
        try:
            edit_texts = self.driver.find_elements(*SearchPageLocators.SEARCH_INPUT)
            debug_info.append(f"EditText elements found: {len(edit_texts)}")
            for i, el in enumerate(edit_texts):
                try:
                    text = el.text if el.text else "EMPTY"
                    enabled = el.is_enabled()
                    debug_info.append(f"  EditText {i}: text='{text}', enabled={enabled}")
                except Exception as e:
                    debug_info.append(f"  EditText {i}: Error - {e}")
        except Exception as e:
            debug_info.append(f"Error finding EditText: {e}")
        
        # Check clear button
        try:
            clear_buttons = self.driver.find_elements(*SearchPageLocators.CLEAR_BUTTON)
            debug_info.append(f"Clear buttons found: {len(clear_buttons)}")
        except Exception as e:
            debug_info.append(f"Error finding clear button: {e}")
            
        # Check current activity and context
        debug_info.append(f"Current activity: {self.driver.current_activity}")
        debug_info.append(f"Current context: {self.driver.context}")
        
        debug_output = "\n".join(debug_info)
        allure.attach(debug_output, "Debug Information", allure.attachment_type.TEXT)
        print(f"\n=== DEBUG SEARCH ELEMENTS ===\n{debug_output}")

    @allure.step("Safely enter search text: {text}")
    def safe_enter_search_text(self, text):
        """Safe method to enter text with multiple fallbacks"""
        try:
            print(f"Attempting to enter text: '{text}'")
            self.debug_search_elements()
            
            # Method 1: Try the normal way
            self.enter_search_text(text)
            allure.attach(f"Text '{text}' entered using normal method", "Success", allure.attachment_type.TEXT)
            print("Text entered successfully using normal method")
            
        except Exception as e:
            allure.attach(f"Normal method failed: {e}", "Error", allure.attachment_type.TEXT)
            print(f"Normal method failed: {e}")
            
            # Method 2: Try using set_text
            try:
                search_input = self.find_element(SearchPageLocators.SEARCH_INPUT)
                search_input.set_text(text)
                allure.attach(f"Text '{text}' entered using set_text", "Success", allure.attachment_type.TEXT)
                print("Text entered successfully using set_text")
            except Exception as e2:
                allure.attach(f"set_text failed: {e2}", "Error", allure.attachment_type.TEXT)
                print(f"set_text failed: {e2}")
                
                # Method 3: Try ADB command
                try:
                    self.driver.execute_script('mobile: type', {'text': text})
                    allure.attach(f"Text '{text}' entered using ADB", "Success", allure.attachment_type.TEXT)
                    print("Text entered successfully using ADB")
                except Exception as e3:
                    allure.attach(f"ADB method failed: {e3}", "Error", allure.attachment_type.TEXT)
                    print(f"ADB method failed: {e3}")
                    raise e3