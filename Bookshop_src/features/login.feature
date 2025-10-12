@login
Feature: Logga in på internetbokhandeln
    Som en registrerad kund hos bokaffären
    Vill användaren kunna logga in på sitt konto

    @smoke
    Scenario: Inloggning med korrekta inloggningsuppgifter
      Given att användaren befinner sig på inloggningssidan 
      When användaren anger sitt användarnamn och lösenord
      And klickar på logga in knappen
      Then ska användaren tas till sin startsida

    @negative
    Scenario Outline: Inloggning med ogiltiga inloggningsuppgifter
	    Given att användaren är registrerad med ”anneli@test.se” och lösenord ”test1111”
	    When användaren försöker logga in med e-post "<email>" och lösenord "<password>"
	    And klickar på logga in knappen
	    Then ska användaren inte kunna logga in
	    And ett "<felmeddelande>" ska visas

      Examples:
        | email			        | password	| felmeddelande			                |
        | annli@test.com	  | test1111	| Det finns ingen användare med den e-mailadressen	|
        | anneli@test.se		| test1121	| Felaktiga inloggningsuppgifter		|
        | anneli@test.se		|		        | Vänligen fyll i ett lösenord		  |
        |			              | test1111	| Vänligen fyll i en e-postaddress	|

    @negative
    Scenario: Inloggning på konto som avslutats
	    Given att användaren är inte längre registrerad som användare hos bokhandeln
	    When användaren försöker logga in med ”anneli@test.se” och lösenord ”test1111”
	    Then ska användaren inte kunna logga in
	    And felmeddelandet ”Det finns ingen användare med den e-mailadressen”

    Scenario: Webbsidan hanterar stora och små bokstäver lika för e-postadressen
      Given att användaren befinner sig på inloggningssidan
      When användaren anger användarnamn "AnnEli@test.se" och lösenord "test1111"
      Then ska användaren loggas in 

    @negative
    Scenario: Inloggningskonto spärras vid för många misslyckade inloggningsförsök
      Given att användaren befinner sig på inloggningssidan
      When användaren anger fel lösenord tre gånger i följd
      Then spärras kontot tillfälligt
      And ett meddelande visas "För många misslyckade försök - försök igen om 10 minuter"

