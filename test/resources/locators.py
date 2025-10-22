# locators.py
from appium.webdriver.common.appiumby import AppiumBy

   
class LoginLocators:
    SMS_LOGIN_TAB = (AppiumBy.XPATH, '//android.widget.TextView[@text="Log in or sign up"]')
    WHATSAPP_LOGIN_TAB = (AppiumBy.XPATH, '//android.widget.TextView[@text="Login via WhatsApp"]')
    PHONE_FIELD        = (AppiumBy.XPATH, '//android.widget.EditText[@text="Enter 10-digit number"]')
    GET_OTP_BUTTON     = (AppiumBy.XPATH, '//android.view.ViewGroup[@content-desc="Get OTP"]')

class OTPLocators:
    OTP_1 = (AppiumBy.XPATH, '(//android.view.ViewGroup[@resource-id="otp-input"])[1]')
    OTP_2 = (AppiumBy.XPATH, '(//android.view.ViewGroup[@resource-id="otp-input"])[2]')
    OTP_3 = (AppiumBy.XPATH, '(//android.view.ViewGroup[@resource-id="otp-input"])[3]')
    OTP_4 = (AppiumBy.XPATH, '(//android.view.ViewGroup[@resource-id="otp-input"])[4]')
    VERIFY_BUTTON      = (AppiumBy.XPATH, '//android.view.ViewGroup[@content-desc="Confirm OTP"]')
    RESEND_OTP         = (AppiumBy.XPATH, '//android.widget.TextView[@text="Resend OTP"]')
    # FALLBACK_WHATSAPP  = (AppiumBy.XPATH, "com.coffye.dqiabm:id/fallbackWhatsApp")
    # FALLBACK_SMS       = (AppiumBy.XPATH, "com.coffye.dqiabm:id/fallbackSMS")

class HomeLocators:
    DASHBOARD          = (AppiumBy.XPATH, "com.coffye.dqiabm:id/home")

class SearchPageLocators:
    # CORRECTED LOCATORS with proper locator types
    SEARCH_INPUT = (AppiumBy.XPATH, "//android.widget.EditText[@bounds='[63,77][720,158]']")
    SEARCH_BAR = (AppiumBy.XPATH, '//android.widget.TextView[@text=""]')
    
    # Clear button
    CLEAR_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "")
    
    # Search suggestions
    SEARCH_SUGGESTION_PEDIGREE = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='Pedigree']")
    SEARCH_SUGGESTION_ADULT_FOOD = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='Pedigree Adult Food']")
    SEARCH_SUGGESTION_DENTASTIX = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='Pedigree Dentastix']")
    SEARCH_SUGGESTION_GRAVY = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='Pedigree Gravy']")
    SEARCH_SUGGESTION_PRO = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='Pedigree Pro']")
    SEARCH_SUGGESTION_PUPPY = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='Pedigree Puppy']")
    
    # Generic suggestion locator
    SUGGESTION_ITEM = (AppiumBy.XPATH, "//android.view.ViewGroup[contains(@content-desc, 'Pedigree')]")
    
    # ADD THESE MISSING LOCATORS:
    SEARCH_RESULT_ITEM = (AppiumBy.XPATH, "//android.view.ViewGroup[contains(@content-desc, 'Pedigree')]")
    NO_RESULTS = (AppiumBy.XPATH, "//android.widget.TextView[@text='No items']")

class WishlistLocators:
    WISHLIST_ICON = (AppiumBy.XPATH, '//android.view.ViewGroup[@content-desc="toolbaricon-toolbar-icon-wishlist"]')
    WISHLIST_PAGE_TITLE = (AppiumBy.XPATH, '//android.widget.TextView[@text="Wishlist"]')
    WISHLIST_PRODUCTS = (AppiumBy.XPATH, "//android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup")
    
    EMPTY_TEXT = (AppiumBy.XPATH, '//android.widget.TextView[@text="No items"]')
    REMOVE_BUTTON = (AppiumBy.XPATH, "//android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[4]/com.horcrux.svg.SvgView/com.horcrux.svg.GroupView/com.horcrux.svg.PathView[2]")

class CartLocators:
    CART_ICON = (AppiumBy.XPATH, '//android.widget.TextView[@text=""]')
    CART_PAGE_TITLE = (AppiumBy.XPATH, '//android.widget.TextView[@text="Cart"]')
    CART_PRODUCTS = (AppiumBy.XPATH, "com.coffye.dqiabm:id/cart_product")
    CONTINUE_SHOPPING = (AppiumBy.XPATH, '//android.view.ViewGroup[@content-desc="Continue Shopping"]')
    EMPTY_CART_TEXT = (AppiumBy.XPATH, '//android.widget.TextView[@text="Your Cart is Empty"]')
    REMOVE_BTN = (AppiumBy.XPATH, '//android.view.ViewGroup[@resource-id="cart-item-remove-button"]/com.horcrux.svg.SvgView/com.horcrux.svg.GroupView/com.horcrux.svg.PathView')
    QUANTITY_INCREASE = (AppiumBy.XPATH, '//android.view.ViewGroup[@resource-id="cart-item-add-button"]')
    QUANTITY_DECREASE = (AppiumBy.XPATH, '//android.view.ViewGroup[@resource-id="cart-item-minus-button"]')
    REVIEW_CART_TEXT=(AppiumBy.XPATH,'//android.widget.TextView[@text="Review cart"]')
class PincodeLocators:
    PINCODE_HEADER = (AppiumBy.XPATH, '//com.horcrux.svg.GroupView/com.horcrux.svg.PathView[2]')
    WHO_POPUP = (AppiumBy.XPATH, '//android.widget.TextView[@text="Who are you shopping for today?"]')
    ENTER_PINCODE_BTN = (AppiumBy.XPATH, '//android.widget.TextView[@text="Enter Pin Code"]')
    PINCODE_INPUT = (AppiumBy.XPATH, '//android.widget.EditText[@text="Enter Pin"]')
    SAVE_BTN = (AppiumBy.XPATH, '//android.view.ViewGroup[@content-desc="Save"]')
    ERROR_MESSAGE = (AppiumBy.XPATH, '//android.widget.TextView[@text="Please enter a valid pincode"]')
    Close1=(AppiumBy.XPATH,'//android.view.ViewGroup[@content-desc="  Enter Pincode"]/com.horcrux.svg.SvgView[2]/com.horcrux.svg.GroupView/com.horcrux.svg.PathView')
    Close2=(AppiumBy.XPATH,'//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[1]/com.horcrux.svg.SvgView/com.horcrux.svg.GroupView/com.horcrux.svg.PathView')

class SideMenuLocators:
    MENU_BUTTON = (AppiumBy.XPATH, "com.coffye.dqiabm:id/menu_button")
    PROFILE_OPTION = (AppiumBy.XPATH, "com.coffye.dqiabm:id/profile_option")
    ORDERS_OPTION = (AppiumBy.XPATH, "com.coffye.dqiabm:id/orders_option")
    WISHLIST_OPTION = (AppiumBy.XPATH, "com.coffye.dqiabm:id/wishlist_option")
    CART_OPTION = (AppiumBy.XPATH, "com.coffye.dqiabm:id/cart_option")
    SETTINGS_OPTION = (AppiumBy.XPATH, "com.coffye.dqiabm:id/settings_option")
    ABOUT_US_OPTION = (AppiumBy.XPATH, "com.coffye.dqiabm:id/about_us_option")
    LOGOUT_OPTION = (AppiumBy.XPATH, "com.coffye.dqiabm:id/logout_option")
    PAGE_HEADER = (AppiumBy.XPATH, "com.coffye.dqiabm:id/page_header")

class SaleLocators:
    SALE_MENU = (AppiumBy.XPATH, "com.coffye.dqiabm:id/sale_menu")
    SALE_BANNER = (AppiumBy.XPATH, "com.coffye.dqiabm:id/sale_banner")
    FIRST_ITEM = (AppiumBy.XPATH, "com.coffye.dqiabm:id/first_sale_item")
    ADD_TO_CART = (AppiumBy.XPATH, "com.coffye.dqiabm:id/add_to_cart")
    PAGE_HEADER = (AppiumBy.XPATH, "com.coffye.dqiabm:id/page_header")

class DogsLocators:
    DOGS_MENU = (AppiumBy.XPATH, "com.coffye.dqiabm:id/dogs_menu")
    DOGS_BANNER = (AppiumBy.XPATH, "com.coffye.dqiabm:id/dogs_banner")
    PAGE_HEADER = (AppiumBy.XPATH, "com.coffye.dqiabm:id/page_header")

class CatsLocators:
    CATS_MENU = (AppiumBy.XPATH, "com.coffye.dqiabm:id/cats_menu")
    CATS_BANNER = (AppiumBy.XPATH, "com.coffye.dqiabm:id/cats_banner")
    PAGE_HEADER = (AppiumBy.XPATH, "com.coffye.dqiabm:id/page_header")

class PharmacyLocators:
    PHARMACY_MENU = (AppiumBy.XPATH, "com.coffye.dqiabm:id/pharmacy_menu")
    PHARMACY_BANNER = (AppiumBy.XPATH, "com.coffye.dqiabm:id/pharmacy_banner")
    PAGE_HEADER = (AppiumBy.XPATH, "com.coffye.dqiabm:id/page_header")

class BrandsLocators:
    BRANDS_MENU = (AppiumBy.XPATH, "com.coffye.dqiabm:id/brands_menu")
    BRANDS_BANNER = (AppiumBy.XPATH, "com.coffye.dqiabm:id/brands_banner")
    PAGE_HEADER = (AppiumBy.XPATH, "com.coffye.dqiabm:id/page_header")

class HenloLocators:
    HENLO_MENU = (AppiumBy.XPATH, "com.coffye.dqiabm:id/henlo_menu")
    HENLO_BANNER = (AppiumBy.XPATH, "com.coffye.dqiabm:id/henlo_banner")
    PAGE_HEADER = (AppiumBy.XPATH, "com.coffye.dqiabm:id/page_header")

class PetFriendlyVillasLocators:
    VILLAS_MENU = (AppiumBy.XPATH, "com.coffye.dqiabm:id/villas_menu")
    VILLAS_BANNER = (AppiumBy.XPATH, "com.coffye.dqiabm:id/villas_banner")
    PAGE_HEADER = (AppiumBy.XPATH, "com.coffye.dqiabm:id/page_header")

class VetConsultationLocators:
    VET_MENU = (AppiumBy.XPATH, "com.coffye.dqiabm:id/vet_menu")
    VET_BANNER = (AppiumBy.XPATH, "com.coffye.dqiabm:id/vet_banner")
    PAGE_HEADER = (AppiumBy.XPATH, "com.coffye.dqiabm:id/page_header")


class ProductLocators:
    # Wishlist button/icon on PDP
    WISHLIST_ICON = (AppiumBy.XPATH, '(//android.widget.TextView[@text=""])[1]')

    # Product title/header on PDP
    PDP_TITLE = (AppiumBy.XPATH, '//android.widget.TextView[@text="Pedigree Chicken and Vegetables Adult Dog Dry Food"]')

    ADD_TO_CART_BTN_PLP=(AppiumBy.XPATH,'(//android.view.ViewGroup[@content-desc="Add to cart"])[1]')
    ADD_TO_CART_BTN_DRAWER=(AppiumBy.XPATH,'//android.view.ViewGroup[@content-desc="Add to cart"]')