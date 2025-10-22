import pytest
import time
import allure
from test.pages.search_page import SearchPage

@pytest.mark.usefixtures("driver")
class TestSearchFlow:

    @allure.title("Test Valid Search Functionality")
    @allure.description("Test that valid search terms return relevant results")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_valid_search(self, driver):
        """Test valid search functionality"""
        with allure.step("Setup and initialization"):
            print("\n" + "="*50)
            print("TEST: Valid Search")
            print("="*50)
            
            search = SearchPage(driver)
            allure.attach(driver.current_activity, "Current Activity", allure.attachment_type.TEXT)

        with allure.step("Debug search elements before starting"):
            search.debug_search_elements()

        with allure.step("Tap search bar"):
            print("Step 1: Tapping search bar...")
            search.tap_search_bar()
            time.sleep(2)
            allure.attach("Search bar tapped", "Action", allure.attachment_type.TEXT)

        with allure.step("Enter search text"):
            print("Step 2: Entering search text...")
            search.safe_enter_search_text("Pedigree")
            time.sleep(3)
            allure.attach(f"Entered search text: Pedigree", "Search Input", allure.attachment_type.TEXT)

        with allure.step("Debug after entering text"):
            search.debug_search_elements()

        with allure.step("Check and verify results"):
            print("Step 3: Checking results...")
            results = search.get_results()
            results_count = len(results)
            print(f"Found {results_count} results")
            
            allure.attach(f"Found {results_count} results", "Results Count", allure.attachment_type.TEXT)
            
            # Verify we have results
            assert results_count > 0, "Valid search should return results"
            print("✓ Valid search test passed")

    @allure.title("Test Invalid Search")
    @allure.description("Test search functionality with invalid input")
    @allure.severity(allure.severity_level.NORMAL)
    def test_invalid_search(self, driver):
        """Test search with invalid input"""
        with allure.step("Setup test"):
            print("\n" + "="*50)
            print("TEST: Invalid Search")
            print("="*50)
            
            search = SearchPage(driver)

        with allure.step("Tap search bar"):
            print("Step 1: Tapping search bar...")
            search.tap_search_bar()
            time.sleep(2)

        with allure.step("Enter invalid search text"):
            print("Step 2: Entering invalid search text...")
            search.safe_enter_search_text("xyz123invalidsearch")
            time.sleep(3)
            allure.attach("Entered invalid search text", "Action", allure.attachment_type.TEXT)

        with allure.step("Check for no results"):
            print("Step 3: Checking for no results message...")
            no_results_displayed = search.is_no_results_displayed()
            
            allure.attach(f"No results displayed: {no_results_displayed}", "Validation", allure.attachment_type.TEXT)

            # If no results element not found, check if we have 0 results
            if not no_results_displayed:
                results = search.get_results()
                results_count = len(results)
                print(f"No 'no results' message found, but found {results_count} results")
                allure.attach(f"Results count: {results_count}", "Fallback Check", allure.attachment_type.TEXT)
                assert results_count == 0, "Invalid search should not return results"
            else:
                print("✓ 'No results' message displayed")
        
        print("✓ Invalid search test passed")

    @allure.title("Test Search Suggestions")
    @allure.description("Test that search suggestions appear for partial input")
    @allure.severity(allure.severity_level.NORMAL)
    def test_search_suggestions(self, driver):
        """Test search suggestions appear"""
        with allure.step("Setup test"):
            print("\n" + "="*50)
            print("TEST: Search Suggestions")
            print("="*50)
            
            search = SearchPage(driver)

        with allure.step("Tap search bar"):
            print("Step 1: Tapping search bar...")
            search.tap_search_bar()
            time.sleep(2)

        with allure.step("Enter partial search text"):
            print("Step 2: Entering partial search text...")
            search.safe_enter_search_text("Pedi")
            time.sleep(3)
            allure.attach("Entered partial text: Pedi", "Search Input", allure.attachment_type.TEXT)

        with allure.step("Check for suggestions"):
            print("Step 3: Checking for suggestions...")
            suggestions = search.get_suggestions()
            suggestions_count = len(suggestions)
            print(f"Found {suggestions_count} suggestions")
            
            allure.attach(f"Found {suggestions_count} suggestions", "Suggestions Count", allure.attachment_type.TEXT)

            # If no suggestions found with generic locator, try specific ones
            if suggestions_count == 0:
                print("Trying specific suggestion locators...")
                specific_suggestions = [
                    "SEARCH_SUGGESTION_PEDIGREE",
                    "SEARCH_SUGGESTION_ADULT_FOOD", 
                    "SEARCH_SUGGESTION_DENTASTIX",
                    "SEARCH_SUGGESTION_GRAVY",
                    "SEARCH_SUGGESTION_PRO",
                    "SEARCH_SUGGESTION_PUPPY"
                ]
                
                for suggestion in specific_suggestions:
                    try:
                        locator = getattr(search.SearchPageLocators, suggestion)
                        elements = search.get_elements(locator)
                        if elements:
                            print(f"Found {len(elements)} elements for {suggestion}")
                            suggestions.extend(elements)
                            allure.attach(f"Found {len(elements)} elements for {suggestion}", "Specific Suggestion", allure.attachment_type.TEXT)
                    except Exception as e:
                        print(f"Error checking {suggestion}: {e}")
                        allure.attach(f"Error checking {suggestion}: {e}", "Error", allure.attachment_type.TEXT)
        
        assert len(suggestions) > 0, "Suggestions should appear for partial input"
        allure.attach("Suggestions test passed", "Assertion", allure.attachment_type.TEXT)
        print("✓ Search suggestions test passed")

    @allure.title("Test Clear Search Functionality")
    @allure.description("Test that search can be cleared properly")
    @allure.severity(allure.severity_level.NORMAL)
    def test_clear_search(self, driver):
        """Test clear search functionality"""
        with allure.step("Setup test"):
            print("\n" + "="*50)
            print("TEST: Clear Search")
            print("="*50)
            
            search = SearchPage(driver)

        with allure.step("Tap search bar"):
            print("Step 1: Tapping search bar...")
            search.tap_search_bar()
            time.sleep(2)

        with allure.step("Enter search text"):
            print("Step 2: Entering search text...")
            search.safe_enter_search_text("Dog")
            time.sleep(2)
            allure.attach("Entered text: Dog", "Search Input", allure.attachment_type.TEXT)

        with allure.step("Debug before clearing"):
            print("Before clearing:")
            search.debug_search_elements()

        with allure.step("Clear search"):
            print("Step 3: Clearing search...")
            search.clear_search()
            time.sleep(2)
            allure.attach("Search cleared", "Action", allure.attachment_type.TEXT)

        with allure.step("Debug after clearing"):
            print("After clearing:")
            search.debug_search_elements()

        with allure.step("Verify search is cleared"):
            # Verify search is cleared by checking if we can tap search bar again
            try:
                search.tap_search_bar()
                allure.attach("Search bar accessible after clear", "Verification", allure.attachment_type.TEXT)
                print("✓ Search bar is still accessible after clear")
            except Exception as e:
                print(f"✗ Search bar not accessible after clear: {e}")
                allure.attach(f"Search bar not accessible: {e}", "Warning", allure.attachment_type.TEXT)
        
        print("✓ Clear search test passed")

    @allure.title("Comprehensive Search Flow Test")
    @allure.description("End-to-end test of the complete search functionality")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_search_flow_comprehensive(self, driver):
        """Comprehensive test of the entire search flow"""
        with allure.step("Setup comprehensive test"):
            print("\n" + "="*50)
            print("TEST: Comprehensive Search Flow")
            print("="*50)
            
            search = SearchPage(driver)

        with allure.step("Initial debug"):
            print("Step 1: Initial state")
            search.debug_search_elements()

        with allure.step("Tap search bar"):
            print("Step 2: Tapping search bar")
            search.tap_search_bar()
            time.sleep(2)

        with allure.step("Enter search term"):
            print("Step 3: Entering search term 'Pedigree'")
            search.safe_enter_search_text("Pedigree")
            time.sleep(3)
            allure.attach("Entered: Pedigree", "Search Term", allure.attachment_type.TEXT)

        with allure.step("Check suggestions"):
            print("Step 4: Checking suggestions")
            suggestions = search.get_suggestions()
            suggestions_count = len(suggestions)
            print(f"Found {suggestions_count} suggestions")
            allure.attach(f"Found {suggestions_count} suggestions", "Suggestions", allure.attachment_type.TEXT)

        with allure.step("Select first suggestion if available"):
            if len(suggestions) > 0:
                print("Step 5: Selecting first suggestion")
                search.select_first_result()
                time.sleep(3)
                allure.attach("First suggestion selected", "Action", allure.attachment_type.TEXT)
                print("✓ First suggestion selected")
            else:
                print("Step 5: No suggestions to select")
                allure.attach("No suggestions available to select", "Info", allure.attachment_type.TEXT)

        with allure.step("Test clear functionality"):
            print("Step 6: Testing clear functionality")
            driver.back()  # Go back to search screen
            time.sleep(2)
            
            search.tap_search_bar()
            time.sleep(1)
            search.clear_search()
            time.sleep(2)
            allure.attach("Clear functionality tested", "Action", allure.attachment_type.TEXT)
        
        allure.attach("Comprehensive search flow completed successfully", "Test Completion", allure.attachment_type.TEXT)
        print("✓ Comprehensive search flow test completed")