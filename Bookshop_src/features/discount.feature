@discount
Feature: Rabattberäkning
    För att uppmuntra till större köp
    Som kund
    Vill kunden få en automatiskt tillagd rabatt vid tillägg av flera böcker i varukorgen

    
    Scenario Outline: Beräkna totalpris vid rabatt av mer än 3 böcker i varukorgen
      Given att användaren är inloggad på webbsidan
      And att varukorgen innehåller <antal> böcker med styckpris <a-pris> kr
      When mer än 3 böcker läggs i varukorgen
      Then ska rabatten vara <rabatt_procent>%
      And varukorgen visa ett totalpris på <totalpris>

		  Examples:
		    | antal			| a-pris	| rabatt_procent	| totalpris	|
		    | 1				  | 150	    | 0				        | 150		    |
		    | 3				  | 150	    | 0				        | 450		    |
		    | 5				  | 50		  | 10				      | 225		    |
        | 10				| 100	    | 10				      | 900		    |
		
		
	  Scenario Outline: Ingen rabatt ges om användaren inte har ett konto
		  Given att användaren inte är en registrerad kund
		  When användaren lägger <antal> böcker i varukorgen med styckpris <a-pris> kr
		  Then ska totalpriset inte innehålla någon rabatt
		
		  Examples:
		    | antal			| a-pris	| totalpris	|
		    | 1				  | 150	    | 150		    |
		    | 3				  | 450	    | 450		    |
		    | 5				  | 50		  | 250		    |
		    | 10				| 100	    | 1000		  |

    @negative
    Scenario Outline: Hantering av ogiltiga varukorgsvärden vid beräkning av totalpris
		  Given att användaren är inloggad på webbsidan
		  And att användaren har lagt <antal> böcker i varukorgen
		  When systemet räknar ut rabatten i varukorgen
		  Then ska "<felmeddelande>" visas
		
		  Examples:
		    | antal	  | felmeddelande		                  	|
		    | -100	  | Negativt värde är inte tillåtet			|
		    | 5000	  | För många böcker i varukorgen, max antal är 99st		|
		