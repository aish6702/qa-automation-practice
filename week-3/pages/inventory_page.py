class InventoryPage:
    def __init__(self, page):
        self.page = page
        self.title = page.locator('[data-test="title"]')
        self.inventory_items = page.locator(".inventory_item")
        self.sort = page.locator('[data-test="product-sort-container"]')
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")

    def add_backpack(self):
        self.page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()

    def remove_backpack(self):
        self.page.locator('[data-test="remove-sauce-labs-backpack"]').click()

    def open_cart(self):
        self.cart_link.click()
