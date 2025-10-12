@orderhistory
Feature: Visa beställningshistorik
    För att kunna följa upp sina tidigare beställningar
    Som inloggad användare
    Vill användaren kunna visa sin beställningshistorik och detaljer om beställningarna

    Background:
      Given att användaren är inloggad på webbsidan

    Scenario: Användaren har inga tidigare beställningar
	    And inte har gjort några beställningar
	    When användaren går till sidan för beställningshistorik
	    Then ska ett meddelande visas med texten ”Du har inga tidigare beställningar”

    @smoke
    Scenario: Användaren har tidigare beställningar 
      And användaren har gjort tidigare beställningar
	    When användaren går till sidan för beställningshistorik
	    Then ska en lista med tidigare beställningar visas med köpdatum, totalbelopp och bokdetaljer

    Scenario: Användaren ser sin beställningshistorik i ordning
      And användaren har gjort tidigare beställningar
      When användaren går till sidan för beställningshistorik
      Then ska listan med tidigare beställningar visas i fallande datumordning

    @performance
    Scenario: Webbsidan kan hantera historik av många beställningar av samma användare
      And användaren har gjort 1000 tidigare beställningar
      When användaren går till sidan för beställningshistorik
      Then ska listan med tidigare beställningar visas inom rimlig tid
      And listan ska vara uppdelad med bläddringsmöjlighet
