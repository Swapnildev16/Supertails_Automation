import pytest
from test.pages.wishlist_page import WishlistPage

@pytest.mark.usefixtures("driver")
class TestWishlistFlow:

    def test_open_wishlist_page(self, driver):
        wishlist = WishlistPage(driver)
        wishlist.open_wishlist()
        assert wishlist.is_wishlist_page_displayed(), "Wishlist page should be displayed"

    def test_empty_wishlist(self, driver):
        wishlist = WishlistPage(driver)
        wishlist.open_wishlist()
        assert wishlist.is_empty_wishlist(), "Empty wishlist text should be displayed"


