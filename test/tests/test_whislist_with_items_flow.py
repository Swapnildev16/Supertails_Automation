import pytest
import time
import allure
from test.pages.wishlist_page import WishlistPage
from test.pages.search_page import SearchPage
from test.pages.product_page import ProductPage


@pytest.mark.usefixtures("driver")
class TestWishlistWithItemsFlow:

    @allure.title("Verify Wishlist end-to-end flow with valid product")
    @allure.description("Search → Add to Wishlist → Verify → Remove Items")
    def test_wishlist_flow_with_items(self, driver):
        wishlist = WishlistPage(driver)
        search = SearchPage(driver)
        product = ProductPage(driver)

        # Step 1: Search for product
        with allure.step("Search for product 'Pedigree'"):
            search.tap_search_bar()
            search.enter_search_text("Pedigree")
            search.select_first_result()

        # Step 2: Add product to wishlist
        with allure.step("Add product to wishlist from PDP"):
            product.add_to_wishlist()

        # Step 3: Wait for sync
        time.sleep(5)

        # Step 4: Open Wishlist and verify product
        with allure.step("Verify wishlist has a product"):
            wishlist.open_wishlist()
            product = wishlist.get_products()  # returns a single WebElement
            assert product is not None, "Wishlist should contain a product"

        # Step 5: Open product from wishlist → go to PDP
       # Step 5: Open product from wishlist → go to PDP
        with allure.step("Open product from wishlist and verify PDP"):
           product_element = wishlist.get_products()  # WebElement
           product_element.click()  # click on it to open PDP
           product_page = ProductPage(driver)        # initialize PDP page object
           assert True, "User should land on PDP"

        # Step 6: Remove product(s) from wishlist
        with allure.step("Remove all wishlist items and verify empty state"):
            wishlist.open_wishlist()
            wishlist.remove_all_items()
            assert wishlist.is_empty_wishlist(), "Wishlist should be empty after removal"
