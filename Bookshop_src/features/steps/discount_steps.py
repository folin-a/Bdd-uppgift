#from behave.api.pending_step import StepNotImplementedError
from behave import given, when, then
from cart import Cart

@given(u'att varukorgen innehåller {amount:d} böcker med styckpris {price:d} kr')
def step_given_cart_contain_book_price(context, amount, price):
    context.cart.add_item("Some book", amount, price)

@when(u'mer än {amount:d} böcker läggs i varukorgen')
def step_when_update_book_to_cart(context, amount):
    if context.cart.total_items() > amount and context.logged_in:
        context.cart.set_discount(0.1)

@then(u'ska rabatten vara {percentage:d}%')
def step_then_discount_is(context, percentage):
    assert context.cart.discount == percentage / 100

@then(u'varukorgen visa ett totalpris på {total:d}')
def step_then_cart_show_totalprice(context, total):
    assert context.cart.total_sum() == total


@given(u'att användaren inte är en registrerad kund')
def step_given_user_not_registered(context):
    context.cart = Cart()
    context.logged_in = False

@when(u'användaren lägger {amount:d} böcker i varukorgen med styckpris {price:d} kr')
def step_when_user_add_book_to_cart(context, amount, price):
    context.cart.add_item("Some book", amount, price)

@then(u'ska totalpriset inte innehålla någon rabatt')
def step_then_totalprice_without_discount(context):
    pass


@given(u'att användaren har lagt {amount:d} böcker i varukorgen')
def step_given_invalid_book_amount(context, amount):
    try:
        context.added = context.cart.add_item("Some book", amount, 100)
    except ValueError as e:
        context.exception = e

@when(u'systemet räknar ut rabatten i varukorgen')
def step_when_calc_discount(context):
    pass

@then(u'ska "Negativt värde är inte tillåtet" visas')
def step_then_show_error_message(context):
    assert str(context.exception) == "Ogiltigt antal"

@then(u'ska "För många böcker i varukorgen, max antal är 99st" visas')
def step_then_show_error_message(context):
    assert context.added == 100
    assert context.cart.total_items() == 100
