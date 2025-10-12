#from behave.api.pending_step import StepNotImplementedError
from login import UserManager
from behave import given, then, when


@given(u'att användaren befinner sig på inloggningssidan')
def step_given_user_is_on_loginpage(context):
    context.user_manager = UserManager()
    context.user_manager.register("anneli@test.se", "test1111")

@when(u'användaren anger sitt användarnamn och lösenord')
def step_when_username_password(context):
    context.user = "anneli@test.se"
    context.password = "test1111"

@when(u'klickar på logga in knappen')
def step_when_click_login(context):
    context.session, context.error = context.user_manager.login(context.user, context.password)

@then(u'ska användaren tas till sin startsida')
def step_then_user_will_login(context):
    assert context.session != None


@given(u'att användaren är registrerad med ”{user}” och lösenord ”{password}”')
def step_given_user_is_reg_with_username_password(context, user, password):
    context.user_manager = UserManager()
    context.user_manager.register(user, password)

@when(u'användaren försöker logga in med e-post "{user}" och lösenord "{password}"')
def step_when_login_incorrect_username_password(context, user, password):
    context.user = user
    context.password = password

@when(u'användaren försöker logga in med e-post "{user}" och lösenord ""')
def step_when_login_with_empty_password(context, user):
    context.user = user
    context.password = ""

@when(u'användaren försöker logga in med e-post "" och lösenord "{password}"')
def step_when_login_with_empty_user(context, password):
    context.user = ""
    context.password = password

@then(u'ett "{message}" ska visas')
def step_then_show_message(context, message):
    print(message)
    assert context.error == message


@given(u'att användaren är inte längre registrerad som användare hos bokhandeln')
def step_given_user_not_registered(context):
    context.user_manager = UserManager()
    context.user_manager.register("anneli@test.se", "test1111")
    context.user_manager.deregister("anneli@test.se")

@when(u'användaren försöker logga in med ”{user}” och lösenord ”{password}”')
def step_when_user_try_login_unregistered(context, user, password):
    context.session, context.error = context.user_manager.login(user, password)

@then(u'ska användaren inte kunna logga in')
def step_then_user_cannot_login(context):
    assert context.session == None

@then(u'felmeddelandet ”Det finns ingen användare med den e-mailadressen”')
def step_then_show_email_error_message(context):
    assert context.error == "Det finns ingen användare med den e-mailadressen"


@when(u'användaren anger användarnamn "{user}" och lösenord "{password}"')
def step_when_use_username_password(context, user, password):
    context.session, context.error = context.user_manager.login(user, password)

@then(u'ska användaren loggas in')
def step_then_user_login_successfully(context):
    assert context.session != None


@when(u'användaren anger fel lösenord tre gånger i följd')
def step_when_user_enters_incorrect_password_multiple_times(context):
    context.user_manager.login("anneli@test.se", "a")
    context.user_manager.login("anneli@test.se", "b")
    context.user_manager.login("anneli@test.se", "c")
    context.session, context.error = context.user_manager.login("anneli@test.se", "test1111")

@then(u'spärras kontot tillfälligt')
def step_then_user_account_temp_locked(context):
    assert context.session == None

@then(u'ett meddelande visas "{message}"')
def step_then_show_locked_message(context, message):
    assert context.error == message
