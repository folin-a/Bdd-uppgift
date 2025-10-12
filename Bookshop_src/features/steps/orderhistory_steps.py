#from behave.api.pending_step import StepNotImplementedError
from orderhistory import OrderHistory, OrderHistoryPage
from cart import Item, Cart
from datetime import datetime
from behave import given, when, then


@given(u'att användaren är inloggad på webbsidan')
def user_login_webpage_init(context):
    context.cart = Cart()
    context.history = OrderHistory()
    context.logged_in = True

@given(u'inte har gjort några beställningar')
def given_no_created_orders(context):
    pass

@when(u'användaren går till sidan för beställningshistorik')
def when_open_history(context):
    context.list = context.history.get_history()
    context.page = OrderHistoryPage(context.history)

@then(u'ska ett meddelande visas med texten ”Du har inga tidigare beställningar”')
def step_then_show_message_no_orders(context):
    assert len(context.list) == 0
    assert context.page.get_page(0) == "Du har inga tidigare beställningar"


@given(u'användaren har gjort tidigare beställningar')
def step_given_orders_exist(context):
    context.history.add_order([Item("Lovely Bones", 1, 399), Item("Wheel of Time", 1, 249)], datetime(2025, 3, 2), None)
    context.history.add_order([Item("The Great Hunt", 1, 279)], datetime(2025, 4, 6), None)

@then(u'ska en lista med tidigare beställningar visas med köpdatum, totalbelopp och bokdetaljer')
def step_then_list_book_purchase_details(context):
    page = context.page.get_page(0)
    #Kontrollerar att listan inte är 0
    assert len(page) > 0
    for item in page:
        assert item.total_sum() > 0
        assert item.time != None
        assert len(item.items) > 0

@then(u'ska listan med tidigare beställningar visas i fallande datumordning')
def step_then_list_sorted_decending(context):
    last_time = datetime.max
    for item in context.list:
        assert item.time <= last_time
        last_time = item.time

#Hardcoded to just test this occurance, can be switched into a more generic code to test more things
@given(u'användaren har gjort 1000 tidigare beställningar')
def step_given_many_orders_made(context):
    for i in range(1000):
        context.history.add_order([Item("Lovely Bones", 1, 399), Item("Wheel of Time", 1, 249)], datetime(2025, 3, 2), None)
    context.start = datetime.now()

@then(u'ska listan med tidigare beställningar visas inom rimlig tid')
def step_then_list_show_resonable_loading_time(context):
    elapsed = datetime.now() - context.start
    assert elapsed.total_seconds() < 0.1

@then(u'listan ska vara uppdelad med bläddringsmöjlighet')
def step_big_list_split_into_pages(context):
    assert context.page.pages == int((len(context.list) - 1) / OrderHistoryPage.items_per_page + 1)
    assert len(context.page.get_page(0)) == OrderHistoryPage.items_per_page
