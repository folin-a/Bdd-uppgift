# Bdd-uppgift
Inlämningsuppgift V.41 BDD-Testautomatisering.

Featurefiler:
cart.feature, 
discount.feature, 
login.feature, 
orderhistory.feature

Python-steps:
cart_steps.py, 
discount_steps.py, 
login_steps.py, 
orderhistory_steps.py, 

Python-kod:
cart.py - discount inkluderad i cart.py för strukturens skull, 
login.py, 
orderhistory.py

Programmet består av simulering av en nätbokhandel med grundläggande funktionalitet.
Användaren kan logga in på sitt konto, där går det att se beställningshistorik.
På webbplatsen läggs böcker i en varukorg som automatiskt uppdateras med antal och pris och kan ge 10% rabatt på ett köp för inloggade användare. 
Användaren behöver inte vara inloggad för att kunna söka eller genomföra ett köp, eftersom många kunder föredrar att handla utan att behöva skapa konto – något som annars kan leda till att de väljer en annan butik.

Hur jag löste/genomförde uppgiften:
Jag har försökt lösa uppgiften med fokus på att använda så lite externa bibliotek som möjligt, och istället utnyttja det som Python erbjuder från början.
I mina teststeg har jag använt vissa variabler – även utanför Scenario Outline – för att göra teststegen återanvändbara och enklare att underhålla.
Där "Background" ersätter "given"har jag valt att inte skriva "given" i scenariot som start utan "and" eftersom mina feature filer är relativt små. Hade jag haft längre filer så hade jag antagligen skrivit "given" istället för and (eftersom det är så det läses) för att det ska bli mer lättläst. Bägge ser ut att vara ok ur gherkin perspektiv.
"Tags" är satta ut efter principen att varje feature går att testa för sig, därav feature tag ex: "@cart" osv,  samt grundläggande funktionen per feature är satta som "smoke" för att de måste fungera.
Ytterligare taggar är satta efter typ av test som "negative" men jag har försökt att inte tagga för mycket i dessa filer.
När jag planerade funktionerna utgick jag från typiska kundbeteenden i webbaffärer (inklusive mina egna) och vad som är affärsmässigt fördelaktigt för en onlinebokhandel.
Varukorgen är en självklar grundfunktion, därför byggde jag vidare på den.
- Login-funktionen valde jag eftersom det underlättar för kunder att slippa fylla i köpinformation vid varje köp och möjliggör personliga erbjudanden.
- Beställningshistoriken gör det möjligt för kunder att se tidigare köp, vilket ökar användarupplevelsen och trovärdigheten för butiken.
- Rabattfunktionen valde jag för att skapa ett incitament för kunder att handla fler böcker och återkomma till samma butik.
Jag placerade rabattlogiken i en separat feature-fil istället för att lägga den i cart.feature för att göra det enklare att lägga till nya rabattsatser i framtiden. Detta skapar en tydligare struktur, bättre översikt och enklare underhåll, men den behövde vara i "cart.py" istället för en annan kod-fil av samma anledning, bättre struktur.

- Vad som var lätt och vad som var svårt
Det fanns få delar som kändes lätta i början, men vissa saker blev lite enklare efter hand.

Exempel på vad som blev lättare:
När jag gått igenom fler exempel på Gherkin-syntax online blev det lättare att förstå hur man kan formulera scenarios på rätt sätt.
Att arbeta med feature- och step-filer blev mer intuitivt när jag började se sambanden mellan dem.

Exempel på vad som var svårt:
Att skriva korta och tydliga Gherkin-beskrivningar. Det är lätt att fastna i tekniska detaljer istället för att fokusera på användarbeteenden.
Att koda teststegen i Python, särskilt eftersom jag inte har så mycket erfarenhet av programmering sedan tidigare.
Att formulera ogiltiga testvärden för rabatten var oväntat svårt, eftersom jag tänkte utifrån ett realistiskt system där användaren aldrig skulle kunna skriva in ogiltiga värden (block för minus och maxtak för beställningar), och det var det i slutändan jag valde att ha med i koden vilket gör att det skiljer sig mellan feature och koden för discount.
Att hålla scenarierna korta och följa BDD-principerna var en utmaning, eftersom jag gärna skrev för långa beskrivningar.

Jag hoppas på bra feedback

- Vilka resurser du använde för att lösa del 2, om du löste den.
Eftersom kodningen var den största utmaningen diskuterade jag lösningar med personer i min närhet som har mer erfarenhet av programmering, för att säkerställa att min logik var rimlig.

Jag valde inte att implementera alla extrafunktioner – de jag valde tog redan mycket tid, men jag fokuserade på dem som jag ansåg gav störst värde för användaren.

För login-delen använde jag lektionsmaterialet som grund, men jag tittade även på olika bokhandlars webbsidor för att förstå hur varukorgen används bland annat.

Jag har också läst på och använt följande resurser:
Python-dokumentationen - inbygda funktioner samt moduler som datetime som jag använder. 
w3schools.com (hur vissa saker kan göras)
Stack Overflow -  för diskussioner om bra implementation för kod och gherki (och vad som är dåligt) 
Behave- och Gherkin-dokumentation - om bäst struktur för steps-filerna, i slutändan valde jag det som jag tyckte var mest lättläst vilken antagligen ändras och blir mer modulär ju större filerna blir, tex
separata step-filer osv.
Forumdiskussioner/bloggar om “best practices” inom BDD och testautomatisering (automationpanda mfl.) 
Tidigare övningar och kodexempel (bl.a. från Scrimba)

Detta hjälpte mig både att strukturera koden och att grundläggande förstå hur man kan uttrycka affärsvärde i testscenarier på ett tydligare sätt.
