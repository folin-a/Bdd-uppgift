
#from behave.api.pending_step import StepNotImplementedError
from behave import given, when, then
from cart import Cart

@given(u'att användaren är på bokaffärens startsida')
def step_given_user_on_webpage(context):
    context.cart = Cart()

@given(u'bok visas på webbsidan')
def step_given_book_is_shown(context):
    pass

@when(u'användaren lägger till boken "{book}" med priset {price:d} kr i varukorgen')
def step_when_user_add_book(context, book, price):
    context.cart.add_item(book, 1, price)

@then(u'ska varukorgen visa "{book}"')
def step_then_cart_show_book(context, book):
    assert context.cart.get_item(book) != None
    
@then(u'antal böcker i varukorgen ska vara {amount:d} st')
def step_then_cart_book_amount(context, amount):
    assert context.cart.total_items() == amount

#@then(u'varukorgens summa ska vara {total} kr') #Samma som test på rad 48, därav utkommenterad.
#def step_impl(context, total):
#    assert context.cart.total_sum() == int(total)

@given(u'att användaren har lagt till boken "{book}" med priset {price:d} kr')
def step_given_user_added_book_to_cart(context, book, price):
    context.cart = Cart()
    context.book = book
    context.cart.add_item(book, 1, price)

@when(u'användaren tar bort boken "{book}" från varukorgen')
def step_when_user_remove_book_from_cart(context, book):
    context.cart.remove_item(book, 1)

@then(u'ska boken inte längre visas i varukorgen')
def step_then_book_not_in_cart(context):
    assert context.cart.get_item(context.book) == None

@then(u'varukorgens antal böcker ska vara {amount:d}') 
def step_then_cart_book_amount(context, amount):
    assert context.cart.total_items() == amount

@then(u'varukorgens summa ska vara {total:d} kr') 
def step_then_cart_total_sum(context, total):
    assert context.cart.total_sum() == total

@given(u'att användaren har lagt till tre böcker i varukorgen med en total summa på 927 kr')
def step_given_user_added_three_books(context):
    context.cart = Cart()
    context.cart.add_item("Lovely Bones", 1, 399)
    context.cart.add_item("Wheel of Time", 1, 249)
    context.cart.add_item("The Great Hunt", 1, 279)

@when(u'användaren öppnar varukorgen')
def step_when_user_open_cart(context):
    pass

@then(u'ska varukorgens antal böcker vara {amount:d}st')
def step_then_sum_cart_amount(context, amount):
    context.cart.total_items() == amount

#@then(u'varukorgens summa ska vara {total} kr')
#def step_impl(context, total):
#    assert context.cart.total_sum() == int(total)


@given(u'att användaren har lagt till boken "{book}" en gång i varukorgen')
def step_given_user_has_specific_book_in_cart(context, book):
    context.cart = Cart()
    context.book = book
    context.cart.add_item(book, 1, 399)

@when(u'användaren lägger till samma bok igen')
def step_when_user_add_same_book_as_in_cart(context):
    context.cart.add_item(context.book, 1, 399)

@then(u'ska antalet för boken "{book}" vara {amount:d}st')
def step_then_cart_book_amount_increase(context, book, amount):
    amount, price = context.cart.get_item(book)
    assert amount == amount

@then(u'boken ska bara visas med en rad i varukorgen')
def step_then_book_in_cart_shown_once(context):
    assert len(context.cart.contents) == 1


#@then(u'varukorgens summa ska vara {total} kr') Samma som test på rad 48, därav utkommenterad.
#def step_impl(context):
#    assert context.cart.total_sum() == int(total)


@given(u'att användaren har böcker i varukorgen')
def step_given_cart_has_books(context):
    context.cart = Cart()
    context.cart.add_item("Lonely Bones", 1, 399)

@when(u'användaren tömmer varukorgen')
def step_when_user_empty_cart(context):
    context.cart.clear()

@then(u'ska varukorgen vara tom')
def step_then_cart_empty(context):
    assert context.cart.total_items() == 0
