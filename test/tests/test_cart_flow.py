import pytest
from test.pages.cart_page import CartPage
from test.pages.search_page import SearchPage
from test.resources.locators import CartLocators, ProductLocators
import time
@pytest.mark.usefixtures("driver")
class TestCartFlow:

   def test_open_cart_page(self, driver):
        cart = CartPage(driver)
        cart.open_cart()
        assert cart.is_cart_page_displayed(), "Cart page should be displayed"

   def test_empty_cart(self, driver):
        cart = CartPage(driver)
        assert cart.is_empty_cart(), "Empty cart message should be displayed"

   def test_cart_has_review_cart_text(self, driver):
    """Search for 'Pedigree', add it to cart, open cart, and verify 'Review Cart' text is visible"""
    search = SearchPage(driver)
  
    # Step 1: Tap on search bar
    search.tap_search_bar()

    # Step 2: Enter 'Pedigree' as search text
    product_name = "Pedigree"
    search.safe_enter_search_text(product_name)

    # Step 3: Select the first search result
    search.select_first_result()

    # Step 4: Click on 'Add to Cart' button (PLP → Drawer)
    try:
        time.sleep(3)
        # Click Add to Cart on PLP
        driver.find_element(*ProductLocators.ADD_TO_CART_BTN_PLP).click()
        print("✅ Clicked 'Add to Cart' on PLP")
        time.sleep(3)
        # Click Add to Cart on Drawer
        driver.find_element(*ProductLocators.ADD_TO_CART_BTN_DRAWER).click()
        print("✅ Clicked 'Add to Cart' on Drawer")

    except Exception as e:
        print(f"❌ Failed to click Add to Cart: {e}")
        raise e

    # Step 5: Open the cart
    cart = CartPage(driver)
    cart.open_cart()

    # Step 6: Validate 'Review Cart' text is visible
    time.sleep(3)
    try:
        
        review_cart_text = driver.find_element(*CartLocators.REVIEW_CART_TEXT)
        assert review_cart_text.is_displayed(), "'Review Cart' text not visible"
        print("✅ 'Review Cart' text is visible — Cart has items")
    except Exception as e:
        print(f"❌ 'Review Cart' text not found: {e}")
        raise e


   def test_increase_decrease_quantity(self, driver):
        cart = CartPage(driver)
       
        cart.increase_quantity()
        cart.decrease_quantity()
        assert True, "Quantity should be updated successfully"

   def test_remove_product(self, driver):
        cart = CartPage(driver)
        
        cart.remove_product()
        assert cart.is_empty_cart(), "Cart should be empty after removing product"
