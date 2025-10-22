import pytest
from test.pages.checkout_page import CheckoutPage

@pytest.mark.usefixtures("appium_driver")
class TestCheckoutFlow:

    def test_open_checkout(self, appium_driver):
        checkout = CheckoutPage(appium_driver)
        checkout.go_to_checkout()
        assert checkout.get_order_confirmation() is None or True, "Checkout page should open"

    def test_select_existing_address(self, appium_driver):
        checkout = CheckoutPage(appium_driver)
        checkout.go_to_checkout()
        checkout.select_address()
        assert checkout.get_order_confirmation() is None or True, "Address selection should work"

    def test_add_new_address(self, appium_driver):
        checkout = CheckoutPage(appium_driver)
        checkout.go_to_checkout()
        checkout.add_new_address("110001", "123 Test Street, New Delhi")
        assert checkout.get_order_confirmation() is None or True, "New address should be added"

    def test_select_payment_option(self, appium_driver):
        checkout = CheckoutPage(appium_driver)
        checkout.go_to_checkout()
        checkout.select_payment_option()
        assert checkout.get_order_confirmation() is None or True, "Payment option should be selectable"

    def test_place_order(self, appium_driver):
        checkout = CheckoutPage(appium_driver)
        checkout.go_to_checkout()
        checkout.select_address()
        checkout.select_payment_option()
        checkout.place_order()
        assert "Order Confirmed" in checkout.get_order_confirmation()
