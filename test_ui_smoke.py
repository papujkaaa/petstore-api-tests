import re
from playwright.sync_api import expect

def test_swagger_ui_is_up(page):
    page.goto("http://localhost:8080")
    expect(page).to_have_title(re.compile("Swagger"))

def test_pet_section_is_visible(page):
    page.goto("http://localhost:8080")
    expect(page.get_by_text(
        "Everything about your Pets")).to_be_visible()

def test_add_pet_section_is_opening_and_have_description(page):
    page.goto("http://localhost:8080")
    page.get_by_role("button", name="post /pet", exact=True).click()
    expect(page.get_by_role("paragraph").filter(has_text="Add a new pet to the store.")).to_be_visible()

def test_authorize_button_is_exists(page):
    page.goto("http://localhost:8080")
    expect(page.get_by_role("button", name="Authorize")).to_be_visible()

def test_get_pet_petid_with_petid_1_returning_200_and_name(page):
    page.goto("http://localhost:8080")

    operation = page.locator(".opblock").filter(has_text="Find pet by ID")

    operation.get_by_role("button", name="get /pet/{petId}", exact=True).click()
    operation.get_by_role("button", name="Try it out").click()
    operation.get_by_role("textbox", name="petId").click()
    operation.get_by_role("textbox", name="petId").fill("1")
    operation.get_by_role("button", name="Execute").click()
    expect(operation.locator("#get_pet__petId__responses").get_by_role("cell", name="200")).to_be_visible()
    expect(operation.get_by_text("\"doggie\"")).to_be_visible()