@cart
Feature: Hantering av varukorg
  För att kunna köpa böcker online
  Som en användare
  Vill användaren kunna lägga till, ta bort och hantera böcker i sin varukorg

  Background: 
	  Given att användaren är på bokaffärens startsida
  
  @smoke
  Scenario Outline: Lägger till böcker i varukorgen
    And bok visas på webbsidan
    When användaren lägger till boken "<titel>" med priset <pris> kr i varukorgen
    Then ska varukorgen visa "<titel>"
    And antal böcker i varukorgen ska vara 1 st
    And varukorgens summa ska vara <pris> kr

    Examples:
      | titel            | pris |
      | Lovely Bones     | 399  |
      | Wheel of Time    | 249  |
      | The Great Hunt   | 279  |

  @smoke
  Scenario: Ta bort bok från varukorgen
    And att användaren har lagt till boken "Lovely Bones" med priset 399 kr
    When användaren tar bort boken "Lovely Bones" från varukorgen
    Then ska boken inte längre visas i varukorgen
    And varukorgens antal böcker ska vara 0
    And varukorgens summa ska vara 0 kr

  Scenario: Varukorgen visar aktuell summa och antal tillagda böcker
    And att användaren har lagt till tre böcker i varukorgen med en total summa på 927 kr
    When användaren öppnar varukorgen
    Then ska varukorgens antal böcker vara 3st
    And varukorgens summa ska vara 927 kr

  Scenario: Varukorgens antal och summa ökar om användaren lägger till en bok som redan finns
    And att användaren har lagt till boken "Lovely Bones" en gång i varukorgen
    When användaren lägger till samma bok igen
    Then ska antalet för boken "Lovely Bones" vara 2st
    And boken ska bara visas med en rad i varukorgen
    And varukorgens summa ska vara 798 kr

  Scenario: Varukorgen töms
    And att användaren har böcker i varukorgen
    When användaren tömmer varukorgen
    Then ska varukorgen vara tom
    And varukorgens antal böcker ska vara 0
    And varukorgens summa ska vara 0 kr
