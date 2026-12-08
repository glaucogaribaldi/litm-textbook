
import json
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")

# Each entry: (chapter, id, question, [optA, optB, optC, optD], correct_index_0_to_4, explanation)
# Note: Option 5 (index 4) is ALWAYS added automatically as "Nessuna delle risposte precedenti"
# and when correct_index == 4, all 4 substantive options (0..3) are historically/technically false!

QUESTIONS = [
    # ==================== CAPITOLO 01 (15 domande) ====================
    ("01", "q01_01", "Quale importante evidenza archeoacustica è emersa dai ritrovamenti nelle grotte sveve di Hohle Fels e Geißenklösterle?", [
        "Flauti paleolitici in osso di grifone e avorio di mammut risalenti a circa 40.000 anni fa, già provvisti di fori calibrati",
        "Tavolette cuneiformi con la prima scala diatonica temperata incisa su argilla",
        "Arpe policorde in bronzo battuto utilizzate per la liturgia funeraria",
        "Trombe metalliche a pistoni intonate sul La a 440 Hz"
    ], 0, "I flauti del Paleolitico superiore rinvenuti nel Giura Svevo (Hohle Fels e Geißenklösterle) dimostrano l'esistenza di strumenti ad altezze discrete già circa 40.000 anni fa."),

    ("01", "q01_02", "Negli esperimenti sul monocordo attribuiti a Pitagora, quale rapporto tra le lunghezze di una corda tesa produce l'intervallo consonante di quinta giusta?", [
        "Il rapporto 2:1",
        "Il rapporto 3:2",
        "Il rapporto 4:3",
        "Il rapporto 9:8"
    ], 1, "Il rapporto 2:1 genera l'ottava, il rapporto 3:2 genera la quinta giusta e il rapporto 4:3 genera la quarta giusta."),

    ("01", "q01_03", "In una corda vibrante di lunghezza L, che cosa determina principalmente il timbro caratteristico di uno strumento acustico?", [
        "Esclusivamente la tensione meccanica del pirolo espressa in Newton",
        "La presenza, il numero e l'intensità relativa degli armonici superiori (multipli interi della frequenza fondamentale)",
        "La sola ampiezza picco-picco della fondamentale priva di armonici",
        "La temperatura dell'aria all'interno dell'astuccio dello strumento"
    ], 1, "Il timbro dipende dallo spettro armonico, ovvero dall'energia relativa dei modi superiori di vibrazione (2f₀, 3f₀, 4f₀...) rispetto alla fondamentale f₀."),

    ("01", "q01_04", "Che cos'è il cosiddetto 'comma pitagorico' nella teoria dell'accordatura?", [
        "Un segno grafico introdotto nel Rinascimento per indicare il respiro dei coristi",
        "Lo scarto matematico per cui dodici quinte pure (rapporto 3:2) non coincidono esattamente con sette ottave pure (rapporto 2:1)",
        "La leva meccanica che impedisce al martelletto del pianoforte di rimbalzare sulla corda",
        "L'unità di misura dell'assorbimento acustico delle pareti in pietra delle cattedrali"
    ], 1, "Concatenando 12 quinte pure ((3/2)¹² ≈ 129,746) si supera l'altezza di 7 ottave pure (2⁷ = 128) di un piccolo intervallo detto comma pitagorico (~23,46 cent)."),

    ("01", "q01_05", "Quale innovazione meccanica introdusse Bartolomeo Cristofori a Firenze intorno al 1700 nel suo 'gravecembalo col piano e forte'?", [
        "Un plettro in penna di corvo azionato da una molla elettromagnetica",
        "Un meccanismo di martelletti rivestiti dotati di scappamento, capaci di percuotere la corda e liberarla subito in base al tocco",
        "Una cassa armonica interamente in ghisa fusa ad alta tensione senza tavola in legno",
        "Un sistema di valvole pneumatiche alimentate da mantici a pedale"
    ], 1, "Cristofori sostituì i saltarelli a pizzico del clavicembalo con martelletti a scappamento, permettendo di graduare l'intensità dal piano al forte attraverso la forza del tocco."),

    ("01", "q01_06", "Qual è il principio cardine del temperamento equabile a dodici suoni per ottava?", [
        "Mantenere tutte le quinte perfettamente pure al rapporto 3:2 scaricando l'errore su una sola quinta del lupo",
        "Suddividere l'ottava in dodici semitoni esattamente uguali (rapporto radice dodicesima di 2), distribuendo l'errore in modo uniforme",
        "Accordare gli strumenti a tastiera esclusivamente sulla serie armonica naturale di Do senza usare i tasti neri",
        "Eliminare le terze maggiori e minori dalla pratica compositiva"
    ], 1, "Il temperamento equabile divide l'ottava in 12 semitoni identici da 100 cent ciascuno (2^(1/12)), consentendo di modulare liberamente in tutte le 24 tonalità."),

    ("01", "q01_07", "Quale opera di Johann Sebastian Bach (1722) celebrò le possibilità creative offerte dai nuovi sistemi di temperamento su tutte le tonalità?", [
        "L'Arte della Fuga per organo idraulico",
        "Il Clavicembalo ben temperato (24 Preludi e Fughe in tutte le tonalità maggiori e minori)",
        "I Concerti Brandeburghesi per sintetizzatore modulare",
        "Le Variazioni Goldberg per fortepiano elettrico"
    ], 1, "Nel 1722 Bach completò il primo libro de Il clavicembalo ben temperato, dimostrando la possibilità di comporre e modulare attraverso tutte le 12 tonalità maggiori e 12 minori."),

    ("01", "q01_08", "In che modo l'acustica degli spazi architettonici ha storicamente orientato la scrittura musicale?", [
        "Gli spazi molto riverberanti come le cattedrali gotiche favorivano canti lenti e tenuti, mentre sale più asciutte permettevano articolazioni rapide e cambi armonici veloci",
        "Le cattedrali medievali erano rivestite di pannelli fonoassorbenti per eseguire il bebop ad alta velocità",
        "L'architettura non ha mai avuto alcuna influenza sul tempo o sull'armonia dei brani",
        "I teatri d'opera italiani avevano un tempo di riverbero superiore ai 15 secondi per coprire le voci dei cantanti"
    ], 0, "Come evidenziato da David Byrne e dagli studi di acustica storica, il tempo di riverberazione della sala agisce come una cassa armonica esterna che plasma tempi, densità e articolazione."),

    ("01", "q01_09", "Che cosa dimostra la celebre opera 4'33'' (1952) di John Cage?", [
        "Che il silenzio assoluto esiste solo all'interno di un teatro sinfonico tradizionale",
        "Che anche in assenza di note suonate dall'interprete, lo spazio, il pubblico e l'ambiente acustico producono un paesaggio sonoro sempre attivo",
        "Che un pianoforte preparato può imitare perfettamente il suono di una batteria elettronica",
        "Che l'orecchio umano non percepisce frequenze inferiori a 4.000 Hz"
    ], 1, "In 4'33'' l'esecutore non suona alcuna nota per tre movimenti, spostando l'attenzione dell'ascolto sui suoni involontari dell'ambiente e del pubblico."),

    ("01", "q01_10", "Nella Sonata op. 27 n. 2 'Chiaro di luna' di Ludwig van Beethoven, quale caratteristica tecnica del pianoforte viene sfruttata nel primo movimento?", [
        "Il pizzico metallico dei saltarelli in ottone tipico del clavicembalo fiammingo",
        "La risonanza prolungata delle corde ottenuta tenendo sollevati gli smorzatori tramite il pedale, insieme al contrasto dinamico tra accompagnamento e canto",
        "L'amplificazione elettrica tramite pick-up magnetici installati sotto la tavola armonica",
        "L'accordatura pitagorica pura priva di terze armoniche"
    ], 1, "Beethoven indica di suonare 'senza sordini' (con gli smorzatori alzati), sfruttando la simpatia delle corde e la dinamica continua del fortepiano/pianoforte."),

    ("01", "q01_11", "Che cosa sono i 'battimenti acustici' percepibili quando due suoni di frequenza molto vicina (es. 440 Hz e 444 Hz) suonano contemporaneamente?", [
        "Una distorsione digitale causata dal superamento dello 0 dBFS",
        "Un'oscillazione periodica del volume percepito la cui frequenza è pari alla differenza tra le due frequenze (nell'esempio, 4 pulsazioni al secondo)",
        "Un riverbero artificiale generato da una lastra metallica nello studio",
        "Un fenomeno che si verifica solo quando due note distano più di tre ottave"
    ], 1, "L'interferenza costruttiva e distruttiva tra due onde di frequenza f₁ e f₂ vicine produce una modulazione d'ampiezza (battimento) di frequenza |f₂ - f₁|."),

    ("01", "q01_12", "Per quale motivo i liutai cremonesi del Seicento e Settecento selezionavano abete rosso per la tavola armonica e acero per fondo e fasce del violino?", [
        "Perché erano gli unici due legni ignifughi disponibili in Europa",
        "Per combinare l'elevata elasticità e leggerezza dell'abete (che irradia le vibrazioni) con la densità e rigidità strutturale dell'acero",
        "Perché l'abete rosso impediva qualsiasi vibrazione superiore ai 500 Hz",
        "Perché il violino non possiede alcuna cassa di risonanza ma amplifica il suono tramite una tromba in ottone"
    ], 1, "La tavola in abete rosso trasforma l'energia delle corde in onde di pressione grazie al suo rapporto rigidità/peso, mentre fondo e fasce in acero riflettono e sostengono la struttura."),

    ("01", "q01_13", "Quale fenomeno fisico si verifica toccando leggermente una corda vibrante esattamente a metà della sua lunghezza (L/2)?", [
        "Si forza un nodo al centro che sopprime la fondamentale e fa emergere il secondo armonico (un'ottava sopra)",
        "La corda smette completamente di vibrare in qualsiasi punto",
        "La frequenza si dimezza scendendo di un'ottava sotto la fondamentale",
        "Si ottiene un'onda quadra priva di armonici pari e dispari"
    ], 0, "Creando un punto immobile (nodo) a metà corda (L/2), la corda vibra in due segmenti uguali di lunghezza L/2, raddoppiando la frequenza (2f₀, ottava superiore)."),

    ("01", "q01_14", "Quale tra queste affermazioni descrive correttamente il funzionamento del clavicembalo rispetto al pianoforte?", [
        "Nel clavicembalo le corde vengono percosse da martelletti in feltro proporzionali al peso del dito",
        "Nel clavicembalo le corde vengono messe in vibrazione da un arco circolare azionato a manovella",
        "Nel clavicembalo la dinamica varia continuamente da pianissimo a fortissimo su ogni singolo tasto",
        "Nel clavicembalo il suono è prodotto da canne d'organo poste sotto la tastiera"
    ], 4, "Nessuna delle quattro opzioni è corretta: nel clavicembalo le corde vengono pizzicate da un plettro (penna) montato su un saltarello, per cui il volume non varia con la forza del tocco."),

    ("01", "q01_15", "Nel pensiero di Rick Rubin (*L'atto creativo*), che ruolo giocano i limiti tecnici di uno strumento o di un mezzo espressivo?", [
        "Costituiscono una barriera insormontabile che impedisce qualsiasi espressione artistica finché non viene rimossa",
        "Costringono l'artista a compiere scelte precise e spesso si trasformano nella firma stilistica stessa dell'opera",
        "Dimostrano che solo gli strumenti digitali a risoluzione infinita possono produrre vera arte",
        "Rendono inutile l'ascolto attivo da parte del musicista e del produttore"
    ], 1, "Come filo conduttore del corso e del testo di Rubin, il limite tecnico non spegne la creatività ma orienta le scelte e diventa spesso la matrice di un nuovo linguaggio."),

    # ==================== CAPITOLO 02 (15 domande) ====================
    ("02", "q02_01", "Prima dell'introduzione del rigo musicale, quale funzione svolgevano i 'neumi in campo aperto' nei manoscritti medievali?", [
        "Indicavano con precisione millimetrica la frequenza in Hertz e il metronomo in BPM per musicisti che non avevano mai udito il brano",
        "Funzionavano come promemoria grafico del profilo melodico (salita o discesa della voce) per cantori che conoscevano già il repertorio a memoria",
        "Rappresentavano le posizioni delle dita sulla tastiera del pianoforte",
        "Codificavano in binario l'ampiezza dell'onda sonora su pergamena"
    ], 1, "I neumi adiastematici (in campo aperto), derivati dai gesti della chironomia, tracciavano l'andamento del canto ma presupponevano la trasmissione orale dell'intervallo esatto."),

    ("02", "q02_02", "Quali innovazioni decisive introdusse Guido d'Arezzo attorno al 1025 per l'apprendimento del canto liturgico?", [
        "La stampa a caratteri mobili in piombo e il metronomo meccanico a molla",
        "Il rigo musicale a quattro linee (tetragramma) con chiavi/colori di riferimento e il sistema di solmisazione basato sulle sillabe dell'Inno a San Giovanni",
        "Il sistema dodecafonico seriale e la partitura grafica circolare",
        "L'incisione fonografica su cilindro di cera"
    ], 1, "Guido d'Arezzo fissò l'altezza esatta degli intervalli sul tetragramma (con linee colorate per Fa e Do) e creò la solmisazione (Ut, Re, Mi, Fa, Sol, La) insieme alla Mano Guidoniana."),

    ("02", "q02_03", "Da quale testo poetico-musicale Guido d'Arezzo ricavò le sei sillabe dell'esacordo (Ut, Re, Mi, Fa, Sol, La)?", [
        "Dal poema epico De rerum natura di Lucrezio",
        "Dalle prime sillabe dei semi-versi dell'inno liturgico Ut queant laxis (Inno a San Giovanni Battista), ciascuno intonato un grado più in alto del precedente",
        "Dai nomi dei sei costruttori di organi della cattedrale di Arezzo",
        "Dalle prime sei lettere dell'alfabeto greco antico"
    ], 1, "Nell'inno Ut queant laxis ciascun emistichio (Ut queant laxis / Resonare fibris / Mira gestorum / Famuli tuorum / Solve polluti / Labii reatum) inizia un grado sopra il precedente."),

    ("02", "q02_04", "Che cosa permise di codificare la 'notazione mensurale' sviluppata a partire dalla Scuola di Notre-Dame e da Franco da Colonia?", [
        "Non solo l'altezza delle note, ma anche la loro durata ritmica proporzionale attraverso la forma geometrica dei segni (longa, brevis, semibrevis)",
        "La composizione chimica dell'inchiostro usato dagli amanuensi",
        "Il posizionamento spaziale dei microfoni panoramici all'interno della chiesa",
        "L'accordatura automatica delle campane in bronzo tramite diapason elettrici"
    ], 0, "Per sincronizzare più voci indipendenti (come negli organa a quattro voci di Pérotin), la notazione dovette misurare il tempo assegnando durate proporzionali esatte a ciascuna figura."),

    ("02", "q02_05", "Per quale motivo l'opera Harmonice Musices Odhecaton A stampata a Venezia nel 1501 da Ottaviano Petrucci rappresenta una svolta storica?", [
        "È il primo disco in gommalacca stampato a livello industriale",
        "È la prima raccolta di musica polifonica stampata con caratteri mobili tramite un procedimento a tripla impressione",
        "È il primo trattato che abolisce completamente l'uso delle note musicali",
        "È il primo manuale per la costruzione di sintetizzatori analogici"
    ], 1, "Petrucci utilizzò tre passaggi di torchio (righi, note e testo/iniziali) per riprodurre in serie la polifonia, inaugurando l'editoria musicale moderna."),

    ("02", "q02_06", "In che modo la stampa musicale del Cinquecento trasformò lo statuto sociale del compositore (come nel caso di Josquin des Prez)?", [
        "Costrinse i compositori a rimanere anonimi per evitare la censura tipografica",
        "Rese la partitura una merce riproducibile su larga scala, diffondendo la fama dell'autore in tutta Europa e fissando il testo dell'opera",
        "Eliminò la necessità di avere esecutori vocali o strumentali",
        "Impose per legge l'esecuzione esclusiva di canti monodici senza accompagnamento"
    ], 1, "Con la stampa, la musica uscì dall'esemplare unico manoscritto: il nome di Josquin divenne un marchio ricercato dagli editori e nasceva la moderna distinzione tra autore ed esecutore."),

    ("02", "q02_07", "Come può essere descritta, dal punto di vista tecnologico, una partitura su pentagramma?", [
        "Come una registrazione analogica continua della pressione acustica reale",
        "Come un grafico bidimensionale a coordinate discrete, in cui l'asse verticale rappresenta l'altezza (frequenza) e l'asse orizzontale lo scorrere del tempo",
        "Come un'analisi spettrale di Fourier capace di catturare ogni micro-inflessione timbrica della voce",
        "Come un supporto magnetico a polarizzazione ultrasonica"
    ], 1, "Il pentagramma opera come un sistema di coordinate cartesiane ante litteram: l'asse Y codifica le altezze discrete e l'asse X la successione e durata temporale."),

    ("02", "q02_08", "Quali aspetti fondamentali dell'evento musicale sfuggono inevitabilmente anche alla partitura tradizionale più dettagliata?", [
        "Il nome delle note e la divisione in battute",
        "La grana timbrica individuale, il micro-fraseggio, l'attacco reale e l'intenzione espressiva dell'interprete nell'istante dell'esecuzione",
        "Il numero dei movimenti che compongono una sinfonia",
        "L'indicazione della chiave di violino o di basso all'inizio del rigo"
    ], 1, "La notazione è una riduzione simbolica (prescrittiva): fissa altezze e durate, ma lascia all'interprete lo spazio vitale del timbro, del gesto e del micro-tempo."),

    ("02", "q02_09", "Che cosa caratterizza Treatise (1963–1967) del compositore britannico Cornelius Cardew?", [
        "È un brano per nastro magnetico a 24 piste registrato agli Abbey Road Studios",
        "È una monumentale partitura grafica di 193 pagine composta da linee, cerchi e forme geometriche prive di chiavi o regole fisse, affidata all'interpretazione creativa dei musicisti",
        "È un trattato matematico sull'accordatura del clavicembalo in epoca barocca",
        "È il primo software di notazione musicale scritto per computer Atari ST"
    ], 1, "Treatise spinge al limite il concetto stesso di scrittura: togliendo chiavi e valori convenzionali, trasforma il segno visivo in un catalizzatore di improvvisazione collettiva."),

    ("02", "q02_10", "Qual è il significato del termine 'chironomia' nella pratica musicale antica e medievale?", [
        "L'arte di guidare l'andamento melodico di un coro disegnando nell'aria il movimento del canto con i gesti delle mani",
        "La tecnica di raschiare la pergamena per riutilizzarla in un nuovo codice",
        "Lo studio delle proporzioni matematiche delle canne d'organo",
        "Il metodo di stampa calcografica su lastre di rame"
    ], 0, "La chironomia usava il gesto della mano del maestro di coro per indicare in tempo reale l'innalzarsi o l'abbassarsi della linea melodica, gesto poi tradotto nei primi neumi."),

    ("02", "q02_11", "Nell'organum quadruplo Viderunt omnes (ca. 1198) di Pérotin, quale rapporto temporale si instaura tra la voce inferiore (tenor) e le voci superiori?", [
        "Tutte e quattro le voci cantano all'unisono con lo stesso identico ritmo sillabico",
        "Il tenor sostiene note lunghissime del canto gregoriano originale come pilastri sonori, mentre le tre voci superiori intrecciano fioriture ritmiche misurate",
        "Le voci superiori tacciono per tutto il brano lasciando spazio a un assolo di liuto",
        "Il brano dura esattamente 30 secondi per rispettare il limite dei cilindri fonografici"
    ], 1, "Nella polifonia di Notre-Dame il tenor dilata le note del canto liturgico in bordoni quasi immobili, sopra i quali le voci superiori danzano secondo i modi ritmici."),

    ("02", "q02_12", "Che cosa rappresentava la 'Mano Guidoniana' nella didattica medievale e rinascimentale?", [
        "Una protesi meccanica in legno per suonare accordi di dodici note sul clavicordo",
        "Una mappa mnemonica e visiva in cui a ciascuna articolazione delle dita della mano corrispondeva un grado preciso del sistema musicale (Gamma ut)",
        "Lo stemma corporativo della tipografia veneziana di Ottaviano Petrucci",
        "Un dispositivo a leva per tendere le corde dell'arpa gotica"
    ], 1, "Indicando con l'altra mano le falangi e le giunture della mano aperta, il maestro faceva solfeggiare a vista gli allievi lungo l'intero sistema di esacordi."),

    ("02", "q02_13", "Qual era la sequenza corretta dei tre passaggi di torchio nella stampa musicale a 'tripla impressione' di Petrucci?", [
        "1) Incisione del solco audio; 2) Galvanoplastica in rame; 3) Pressatura in gommalacca",
        "1) Stampa dei righi musicali vuoti; 2) Stampa delle note allineate sulle linee; 3) Stampa del testo verbale, dei titoli e dei capilettera",
        "1) Stampa a colori della copertina; 2) Rilegatura in pelle; 3) Doratura dei bordi",
        "1) Scansione laser; 2) Conversione MIDI; 3) Stampa inkjet"
    ], 1, "La tripla impressione richiedeva un allineamento tipografico perfetto in tre passaggi distinti sullo stesso foglio: righi, poi note, infine testo e ornati."),

    ("02", "q02_14", "Quale composizione rinascimentale di Josquin des Prez, celebre per la sua espressività sobria a quattro voci, divenne un modello diffuso in tutta Europa grazie alla stampa?", [
        "Mille regretz",
        "Viderunt omnes",
        "Treatise",
        "Gesang der Jünglinge"
    ], 0, "La chanson a quattro voci Mille regretz di Josquin des Prez (così amata anche dall'imperatore Carlo V da essere soprannominata 'La Canción del Emperador') circolò in tutta Europa grazie alle edizioni a stampa."),

    ("02", "q02_15", "Quale tra queste affermazioni sul passaggio dalla tradizione orale alla notazione scritta è storicamente corretta?", [
        "L'invenzione del tetragramma nel 1025 eliminò istantaneamente l'improvvisazione e il ruolo dell'interprete in tutta la musica mondiale",
        "La scrittura musicale sostituì completamente le registrazioni su nastro magnetico realizzate nei monasteri carolingi",
        "Guido d'Arezzo progettò il pentagramma esclusivamente per trascrivere il rumore industriale delle fabbriche",
        "La stampa di Petrucci del 1501 permetteva di ascoltare direttamente la voce registrata di Josquin des Prez senza bisogno di cantanti"
    ], 4, "Nessuna delle quattro risposte precedenti è corretta: la scrittura musicale permise di conservare e coordinare opere complesse a distanza, ma lasciò sempre uno spazio decisivo all'interprete."),

    # ==================== CAPITOLO 03 (15 domande) ====================
    ("03", "q03_01", "Qual era lo scopo del 'Fonautografo' brevettato nel 1857 dal tipografo parigino Édouard-Léon Scott de Martinville?", [
        "Riprodurre ad alto volume concerti operistici nelle piazze tramite altoparlanti a valvole",
        "Tracciare visivamente le vibrazioni sonore su un foglio o cilindro annerito dal nerofumo per studiarle con gli occhi, senza prevedere alcun meccanismo di riascolto",
        "Trasmettere la voce umana via onde radio attraverso l'Oceano Atlantico",
        "Stampare in serie dischi in vinile microsolco a 33 giri"
    ], 1, "Scott de Martinville voleva 'fotografare' graficamente la parola su nerofumo (come il celebre Au clair de la lune del 1860, reso riascoltabile solo nel 2008 tramite scansione ottica)."),

    ("03", "q03_02", "Quale differenza tecnica fondamentale distingueva il Fonografo di Thomas Edison (1877) dal Grammofono di Emile Berliner (1887)?", [
        "Edison usava un raggio laser ottico, mentre Berliner usava un nastro magnetico a cassette",
        "Edison incideva un cilindro in profondità ('hill-and-dale', difficile da duplicare in serie), mentre Berliner incideva un disco piatto con solco a oscillazione laterale, stampabile in migliaia di copie da una matrice metallica",
        "Il Fonografo di Edison funzionava solo con microfoni a condensatore, mentre il Grammofono di Berliner era digitale",
        "Berliner progettò il Grammofono solo per la dettatura negli uffici vietandone l'uso musicale"
    ], 1, "Il disco piatto a incisione laterale di Berliner permise di ricavare per galvanoplastica uno stampo metallico negativo con cui pressare dischi in serie a basso costo."),

    ("03", "q03_03", "Per quale ragione nelle sale d'incisione acustiche (pre-1925) i violinisti utilizzavano spesso il cosiddetto 'Violino Stroh'?", [
        "Perché produceva un suono molto più silenzioso e delicato per non disturbare i cantanti",
        "Perché sostituiva la cassa armonica in legno con una membrana metallica e una tromba direzionale in ottone, concentrando il suono verso il corno di registrazione",
        "Perché era il primo violino MIDI collegabile a un computer tramite cavo seriale",
        "Perché permetteva di suonare sott'acqua durante gli spettacoli circensi"
    ], 1, "Nella registrazione puramente meccanica non esistevano amplificatori: la tromba d'ottone del violino Stroh (1899) proiettava un fascio acustico potente e direzionale dentro l'imbuto d'incisione."),

    ("03", "q03_04", "Qual era la banda di frequenze approssimativa che la tromba acustica e il diaframma meccanico riuscivano a catturare prima del 1925?", [
        "L'intero spettro udibile umano da 20 Hz a 20.000 Hz senza alcuna perdita",
        "Una fascia ristretta concentrata nelle medie frequenze, all'incirca tra 250 Hz e 2.500 Hz, tagliando i bassi profondi e gli acuti brillanti",
        "Esclusivamente gli ultrasuoni superiori a 40.000 Hz",
        "Solo le frequenze sub-bass inferiori a 50 Hz"
    ], 1, "Il sistema meccanico tromba-diaframma agiva come un filtro passa-banda stretto (~250–2.500 Hz), penalizzando contrabbassi, grancassa e armonici acuti."),

    ("03", "q03_05", "Perché le storiche registrazioni milanesi di Enrico Caruso realizzate da Fred Gaisberg nell'aprile 1902 furono così decisive per l'industria discografica?", [
        "Perché Caruso fu il primo cantante a utilizzare l'Auto-Tune e un microfono USB",
        "Perché la sua voce tenorile potente, ricca di armonici medi e povera di basse frequenze disperse, si sposava perfettamente con i limiti della tromba acustica, consacrandolo primo divo discografico mondiale",
        "Perché furono i primi brani registrati su Compact Disc a 16-bit",
        "Perché dimostrarono che l'opera lirica non poteva in alcun modo essere incisa su disco"
    ], 1, "La proiezione vocale di Caruso faceva vibrare con straordinaria chiarezza lo stilo meccanico, portando il disco a 78 giri nei salotti di tutto il mondo."),

    ("03", "q03_06", "In che modo il supporto fisico del disco a 78 giri da 10 pollici ha plasmato la struttura stessa della canzone pop e jazz del Novecento?", [
        "Offrendo 80 minuti continui per facciata, spinse tutti i musicisti a comporre sinfonie di un'ora",
        "Avendo una capienza massima di circa 3 minuti per facciata, consolidò lo standard della forma-canzone di tre minuti",
        "Impedendo fisicamente di registrare strumenti a fiato come la tromba o il clarinetto",
        "Obbligando i cantanti a esibirsi sempre in lingua latina"
    ], 1, "È uno dei più celebri 'phonograph effects' descritti da Mark Katz: il limite fisico di ~3 minuti del 78 giri da 10 pollici è diventato la durata canonica del singolo pop."),

    ("03", "q03_07", "Quali furono le prime due pietre miliari discografiche che tra il 1917 e il 1920 fecero esplodere il mercato del Jazz e del Blues negli Stati Uniti?", [
        "Kind of Blue di Miles Davis (1917) e Aja degli Steely Dan (1920)",
        "Livery Stable Blues della Original Dixieland Jazz Band (1917) e Crazy Blues di Mamie Smith (1920)",
        "Tomorrow Never Knows dei Beatles (1917) e Thriller di Michael Jackson (1920)",
        "Mass Appeal dei Gang Starr (1917) e Believe di Cher (1920)"
    ], 1, "Nel 1917 la ODJB incise Livery Stable Blues (primo successo commerciale jazz) e nel 1920 Mamie Smith incise Crazy Blues, aprendo l'enorme mercato dei 'Race Records'."),

    ("03", "q03_08", "Che cosa cambiò radicalmente nel 1925 con l'introduzione della registrazione elettrica sviluppata dai laboratori Bell e Western Electric?", [
        "Il suono non muoveva più lo stilo con la sola forza dell'aria, ma veniva convertito dal microfono in segnale elettrico e potenziato da amplificatori a valvole, estendendo lo spettro da circa 50 a 6.000 Hz",
        "I dischi in gommalacca vennero sostituiti da file MP3 scaricabili via telefono",
        "I cantanti furono costretti a urlare dieci volte più forte dentro una tromba di ghisa",
        "Venne abolito l'uso dell'ago di riproduzione sui grammofoni domestici"
    ], 0, "La trasduzione elettroacustica (microfono a condensatore + amplificatore valvolare + testina d'incisione elettromagnetica) restituì i bassi profondi, le sibilanti e il respiro della stanza."),

    ("03", "q03_09", "Quale nuovo stile vocale nacque direttamente grazie alla sensibilità del microfono elettrico dopo il 1925?", [
        "Il canto gregoriano monodico da cattedrale",
        "Il 'crooning' (canto intimo, confidenziale e sussurrato a ridosso del microfono, reso celebre da interpreti come Bing Crosby e Billie Holiday)",
        "La proiezione operistica a pieni polmoni senza amplificazione",
        "Il canto difonico gutturale"
    ], 1, "Con il microfono elettrico non serviva più proiettare la voce fino all'ultima fila di un teatro: il cantante poteva sussurrare all'orecchio dell'ascoltatore (crooning)."),

    ("03", "q03_10", "Durante le sessioni acustiche pre-1925, come venivano disposti i musicisti davanti alla tromba di registrazione e perché?", [
        "Tutti seduti comodamente in cerchio a dieci metri di distanza dall'imbuto",
        "Ammassati a distanze millimetrate in base alla potenza dello strumento, e i cantanti dovevano persino arretrare la testa sulle note acute per non far saltare lo stilo dal solco",
        "Ciascun musicista registrava in una cabina isolata in un giorno diverso della settimana grazie al multitraccia",
        "I fiati venivano posizionati dietro una parete di mattoni per aumentarne gli acuti"
    ], 1, "Poiché non esistevano fader né compressori, il 'mixaggio' avveniva fisicamente nello spazio: chi suonava piano stava incollato alla tromba, e sugli acuti ci si allontanava per evitare la saturazione meccanica del solco."),

    ("03", "q03_11", "Nell'ascolto guidato di West End Blues (1928) di Louis Armstrong & His Hot Five, quale dettaglio rivela immediatamente i vantaggi della nuova registrazione elettrica?", [
        "L'assenza totale di qualsiasi strumento a fiato o voce umana",
        "La nitidezza squillante della cadenza iniziale di tromba, la presenza del riverbero naturale della stanza e la delicatezza dello scat vocale dialogato con il clarinetto",
        "L'uso di un loop di batteria elettronica campionata a 12-bit",
        "L'effetto robotico di correzione istantanea dell'intonazione sulla voce"
    ], 1, "Inciso nel 1928 con il nuovo sistema elettrico, West End Blues cattura tutta la dinamica della tromba di Armstrong e il timbro caldo e intimo della sua voce scat."),

    ("03", "q03_12", "Con quale materiale venivano prevalentemente stampati i dischi a 78 giri tra la fine dell'Ottocento e gli anni Quaranta del Novecento?", [
        "Policarbonato trasparente metallizzato in alluminio",
        "Una mescola a base di gommalacca (shellac), resina naturale e polveri minerali, rigida ma fragile agli urti e caratterizzata da un tipico fruscio di superficie",
        "Nastro in poliestere rivestito di biossido di cromo",
        "Cera liquida mantenuta sotto zero"
    ], 1, "I dischi a 78 giri erano pressati in gommalacca (shellac) mista a cariche minerali; il vinile (PVC) per i microsolco a 33 e 45 giri si affermò solo a partire dal 1948."),

    ("03", "q03_13", "Che cosa intende lo studioso Mark Katz con l'espressione 'phonograph effect'?", [
        "Un difetto dell'udito causato dall'ascolto prolungato di grammofoni a manovella",
        "Qualsiasi cambiamento nelle pratiche compositive, esecutive e di ascolto generato dalle caratteristiche e dai limiti della tecnologia di registrazione",
        "Il rumore elettrico a 50 Hz prodotto dai trasformatori a valvole",
        "La tecnica di pulire i dischi con alcol prima della riproduzione"
    ], 1, "Nel libro Capturing Sound (2010), Katz definisce 'phonograph effect' ogni risposta adattiva e creativa dei musicisti alle proprietà della registrazione (come il limite dei 3 minuti o l'uso del vibrato continuo)."),

    ("03", "q03_14", "Perché nelle orchestre jazz e sinfoniche registrate prima del 1925 il contrabbasso a corde veniva spesso sostituito o raddoppiato dalla tuba?", [
        "Perché i contrabbassisti si rifiutavano per motivi sindacali di entrare in sala d'incisione",
        "Perché le basse frequenze pizzicate del contrabbasso si disperdevano nella stanza o facevano deragliare lo stilo, mentre il suono direzionale e ricco di armonici medi della tuba entrava meglio nella tromba",
        "Perché il contrabbasso non era ancora stato inventato nel 1920",
        "Perché la tuba pesava meno di cinquanta grammi"
    ], 1, "La tromba acustica era sorda alle fondamentali basse omnidirezionali del contrabbasso, mentre la campana direzionale della tuba proiettava armonici medi ben leggibili dallo stilo."),

    ("03", "q03_15", "Quale tra le seguenti affermazioni sul Fonografo originale di Thomas Edison del 1877 è corretta?", [
        "Incideva su dischi ottici a lettura laser con codifica PCM a 24-bit",
        "Consentiva di tagliare e incollare il suono con una lametta come il nastro magnetico",
        "Era dotato di 48 canali multitraccia indipendenti con automazione motorizzata",
        "Utilizzava il protocollo MIDI per controllare pianoforti a coda a distanza"
    ], 4, "Nessuna delle quattro risposte precedenti è corretta: il Fonografo del 1877 era un apparato puramente meccanico che incideva un solco verticale su un foglio di stagnola avvolto attorno a un cilindro."),

    # ==================== CAPITOLO 04 (15 domande) ====================
    ("04", "q04_01", "Quale scoperta tecnica perfezionata in Germania sul Magnetophon AEG/BASF stupì il maggiore americano Jack Mullin nel 1945 per l'assenza di fruscio e distorsione?", [
        "La polarizzazione ad alta frequenza (AC Bias), che aggiungeva un segnale ultrasonico alla testina di registrazione linearizzando la risposta magnetica dell'ossido di ferro",
        "La sostituzione del nastro magnetico con un filo di cotone imbevuto d'inchiostro",
        "Il campionamento digitale a 96 kHz su scheda di memoria stato solido",
        "L'incisione meccanica a stilo di zaffiro su cilindro di cera"
    ], 0, "L'AC Bias (polarizzazione a corrente alternata ultrasonica) permise alle particelle ferromagnetiche del nastro di registrare il segnale audio con linearità, bassa distorsione e gamma dinamica inedita."),

    ("04", "q04_02", "Quale trasformazione concettuale avvenne con il passaggio dal disco a incisione diretta al nastro magnetico (come l'Ampex Model 200A del 1948)?", [
        "La registrazione cessò di essere la fotografia intoccabile di un'unica performance continua e divenne un materiale elastico che si poteva tagliare con la lametta, giuntare, rallentare, invertire e sovrapporre",
        "I musicisti persero la possibilità di riascoltare ciò che avevano appena suonato",
        "La durata massima di una registrazione scese da 3 minuti a 4 secondi",
        "Fu vietato per legge l'uso dei microfoni negli studi di registrazione"
    ], 0, "Il nastro separò il tempo dell'esecuzione dal tempo del prodotto finito: con lo splicing (taglio a 45° e nastro adesivo) si potevano unire le parti migliori di take diverse."),

    ("04", "q04_03", "Che cosa intendeva Pierre Schaeffer a Parigi nel 1948 con il concetto di 'Musique Concrète' e di 'oggetto sonoro'?", [
        "Una musica suonata esclusivamente colpendo blocchi di cemento armato con martelli pneumatici",
        "Una composizione costruita partendo da suoni reali registrati (treni, voci, oggetti), isolati su nastro/solco, trasformati e ascoltati per le loro pure qualità timbriche ('ascolto ridotto') indipendentemente dalla causa che li ha prodotti",
        "Il ritorno obbligatorio alla sola partitura scritta su pergamena senza strumenti",
        "L'uso esclusivo di onde sinusoidali pure generate da computer digitali"
    ], 1, "Nel suo studio radiofonico parigino (e poi nel Traité des objets musicaux, 1966), Schaeffer partiva dal suono concreto registrato, manipolandolo tramite loop, tagli, variazioni di velocità e inversione."),

    ("04", "q04_04", "Come veniva generato al Sun Studio di Memphis l'iconico effetto di 'Slapback Tape Echo' sulla voce di Elvis Presley in brani come Mystery Train (1955)?", [
        "Tramite un plug-in VST installato su un computer Macintosh",
        "Sfruttando il breve ritardo fisico (circa 100–150 millisecondi) con cui il nastro magnetico scorreva dalla testina di registrazione alla testina di riproduzione di un secondo registratore Ampex",
        "Collocando un secondo cantante identico che ripeteva ogni sillaba in fondo al corridoio",
        "Facendo rimbalzare il suono contro le montagne rocciose tramite un'antenna radar"
    ], 1, "Poiché sul registratore a nastro la testina di riproduzione (Playback) si trova a pochi centimetri di distanza dopo quella di registrazione (Record), reinviando il segnale riprodotto si otteneva un singolo rimbalzo ritmico."),

    ("04", "q04_05", "Quale problema risolse l'architettura 'Sel-Sync' (Selective Synchronous Recording) sviluppata da Ross Snyder (Ampex) su intuizione di Les Paul?", [
        "Impediva alle corde della chitarra elettrica di scordarsi durante gli assoli",
        "Permetteva di usare temporaneamente i canali già incisi della stessa testina di registrazione per il riascolto, eliminando il ritardo temporale che si aveva ascoltando dalla testina di riproduzione durante le sovraincisioni (overdub)",
        "Raffreddava automaticamente le valvole del microfono Neumann U 47 con azoto liquido",
        "Convertiva automaticamente una traccia mono in un file MIDI a 16 canali"
    ], 1, "Senza Sel-Sync, se il musicista ascoltava la base dalla testina di Playback e registrava sulla testina di Record, la nuova traccia risultava sfasata in ritardo; il Sel-Sync allineò ascolto e incisione sulla medesima testina."),

    ("04", "q04_06", "In che modo i Beatles, George Martin e Geoff Emerick superarono il limite delle sole 4 piste dello Studer J37 durante le sessioni di Revolver e Sgt. Pepper (1966–1967)?", [
        "Usando la tecnica del 'reduction mix' (bouncing): una volta riempite le 4 piste di un primo registratore, le miscelavano su una o due piste di un secondo Studer J37, liberando spazio per nuove sovraincisioni",
        "Acquistando nel 1966 un sistema digitale Pro Tools a 256 tracce",
        "Rinunciando a qualsiasi sovraincisione e registrando sempre tutto in presa diretta mono",
        "Incidendo ciascuno strumento su un cilindro di cera separato"
    ], 0, "Con il 'bouncing' (riversamento tra due macchine Studer J37 a 4 piste), i Beatles poterono stratificare orchestre, cori, nastri rovesciati ed effetti pur lavorando su nastri a sole quattro tracce."),

    ("04", "q04_07", "Quale tecnica ideò il tecnico di Abbey Road Ken Townsend nel 1966 per raddoppiare automaticamente la voce di John Lennon senza costringerlo a cantare due volte la stessa linea?", [
        "L'ADT (Artificial Double Tracking): prelevare il segnale dalla testina di riproduzione durante il mix e inviarlo a un secondo registratore la cui velocità veniva variata con un oscillatore",
        "Il campionamento granulare tramite E-mu SP-1200",
        "La correzione quantizzata tramite Antares Auto-Tune con Retune Speed a zero",
        "L'uso di un megafono meccanico collegato a un cilindro di stagnola"
    ], 0, "L'ADT (Artificial Double Tracking) sfalsava di pochi millisecondi (e variava leggermente di intonazione) una copia su nastro della voce, creando l'effetto ricco di un raddoppio vocale naturale."),

    ("04", "q04_08", "Come fu realizzato il celebre montaggio di Strawberry Fields Forever (1967) dei Beatles?", [
        "Suonando il brano dal vivo davanti a 50.000 spettatori allo Shea Stadium",
        "Tagliando e giuntando con la lametta due versioni registrate in tempi e tonalità differenti (Take 7 in La e Take 26 più veloce in Si bemolle), portate alla stessa tonalità variando la velocità dei registratori (varispeed)",
        "Programmandolo interamente in MIDI su un computer Atari ST",
        "Usando esclusivamente una chitarra acustica e un armonica a bocca senza alcun intervento di studio"
    ], 1, "George Martin e Geoff Emerick accelerarono la prima take e rallentarono la seconda (con gli ottoni e i violoncelli) finché entrambe si incontrarono nella stessa tonalità e velocità al minuto 1:00."),

    ("04", "q04_09", "In Tomorrow Never Knows (1966), come vennero creati i suoni ipnotici (simili a gabbiani, accordi orchestrali e sitar accelerati) che attraversano l'intero brano?", [
        "Invitando una vera colonia di gabbiani marini dentro lo Studio 2 di Abbey Road",
        "Con cinque anelli di nastro magnetico chiusi in loop (tape loops) che giravano su cinque registratori in altre stanze, tenuti in tensione con matite e inviati dal vivo ai fader della console di mixaggio",
        "Usando i preset di fabbrica dello sintetizzatore digitale Yamaha DX7",
        "Scrivendo una partitura grafica su vetro eseguita da un quartetto d'archi"
    ], 1, "I Beatles prepararono a casa anelli di nastro senza fine (tape loops) che ad Abbey Road giravano in contemporanea su cinque macchine, mentre i quattro musicisti muovevano i fader del mixer come uno strumento dal vivo."),

    ("04", "q04_10", "Quale microfono a condensatore valvolare di largo diaframma, introdotto nel 1949, divenne lo standard di riferimento per le voci soliste di Frank Sinatra e dei Beatles ad Abbey Road?", [
        "Il microfono a carbone telefonico del 1890",
        "Il Neumann U 47 (equipaggiato con capsula M7 e valvola VF14, commutabile tra cardioide e omnidirezionale)",
        "Il piezo-elettrico da contatto per chitarra acustica",
        "L'idrofono subacqueo per rilevamenti sonar"
    ], 1, "Il Neumann U 47 (1949) offriva una risposta calda, intima e autorevole sulle medio-alte che ha definito il suono vocale della discografia moderna."),

    ("04", "q04_11", "Qual è l'ordine corretto in cui il nastro magnetico incontra le tre testine lungo il percorso di trasporto di un registratore professionale da studio?", [
        "1) Testina di Riproduzione (Playback) → 2) Testina di Cancellazione (Erase) → 3) Testina di Registrazione (Record)",
        "1) Testina di Cancellazione (Erase) → 2) Testina di Registrazione (Record) → 3) Testina di Riproduzione (Playback)",
        "1) Testina di Registrazione (Record) → 2) Testina di Riproduzione (Playback) → 3) Testina di Cancellazione (Erase)",
        "Il registratore professionale da studio possiede una sola testina fissa senza motore"
    ], 1, "Il nastro passa prima davanti alla testina Erase (che azzera la magnetizzazione precedente), poi davanti alla testina Record (che imprime il nuovo segnale + AC Bias) e infine davanti alla testina Playback (che consente il monitoraggio immediato)."),

    ("04", "q04_12", "Quale tecnica utilizzarono i Beatles nel brano Rain (1966) per dare alla voce di Lennon e alla batteria di Ringo Starr una consistenza timbrica pesante e sognante?", [
        "Registrarono la base strumentale a un tempo più veloce e in una tonalità più acuta, per poi rallentare il nastro master in fase di riversamento e incidervi la voce rallentata",
        "Eliminarono completamente il basso e la batteria dal mix finale",
        "Sostituirono gli strumenti veri con campioni a 8-bit di videogiochi arcade",
        "Incisero il brano su un cilindro di stagnola del 1877"
    ], 0, "Suonando la base veloce e rallentando poi il nastro (varispeed), il timbro dei tamburi e delle chitarre acquistò un peso e un'articolazione impossibili da ottenere a velocità normale, oltre al celebre finale con la voce riprodotta al contrario."),

    ("04", "q04_13", "Che cosa accade dal punto di vista fisico ed estetico quando si spinge un segnale audio ad alto livello su un nastro magnetico analogico?", [
        "Si verifica un clipping digitale istantaneo con rumore metallico inascoltabile",
        "I domini magnetici raggiungono gradualmente la saturazione, producendo una compressione morbida dei picchi e aggiungendo armoniche calde (saturazione da nastro)",
        "Il nastro si trasforma istantaneamente in un raggio laser ottico",
        "Il volume del brano scende a zero decibel assoluti"
    ], 1, "A differenza del limite rigido (0 dBFS) del digitale, il nastro magnetico satura in modo progressivo ('soft clipping'), arrotondando i transienti e arricchendo il timbro di armoniche."),

    ("04", "q04_14", "Quale importante centro di ricerca e composizione elettroacustica fu fondato a Milano nel 1955 da Luciano Berio e Bruno Maderna?", [
        "Lo Studio di Fonologia Musicale della RAI di Milano",
        "Il Sun Studio di Memphis",
        "Gli Abbey Road Studios della EMI",
        "Il Bell Telephone Laboratory del New Jersey"
    ], 0, "Nel 1955 Luciano Berio e Bruno Maderna fondarono lo Studio di Fonologia della RAI di Milano, uno dei poli mondiali della musica elettronica e su nastro insieme a Parigi (GRM) e Colonia (WDR)."),

    ("04", "q04_15", "Nel 1951, con il brano How High the Moon, quale risultato straordinario ottennero Les Paul e Mary Ford?", [
        "Registrarono un'intera orchestra sinfonica di 120 elementi in una cattedrale gotica senza microfoni",
        "Realizzarono un successo mondiale costruito stratificando decine di chitarre e armonie vocali sovraincise (sound-on-sound) dagli stessi due soli musicisti",
        "Pubblicarono il primo album interamente prodotto su smartphone",
        "Inventarono il grammofono a disco piatto in gommalacca"
    ], 1, "Con la tecnica del sound-on-sound (e varieranno anche la velocità del nastro per le chitarre acute), Les Paul e Mary Ford crearono da soli in casa una 'orchestra virtuale' stratificata."),

    # ==================== CAPITOLO 05 (15 domande) ====================
    ("05", "q05_01", "Nel flusso del segnale (Signal Flow) di uno studio di registrazione, qual è la differenza funzionale tra il controllo di 'Gain' (preamplificatore) e il 'Fader' del canale?", [
        "Non c'è alcuna differenza: entrambi sono solo nomi diversi per l'interruttore di accensione del mixer",
        "Il Gain regola l'amplificazione d'ingresso del segnale microfonico (determinando il rapporto segnale/rumore e l'eventuale saturazione), mentre il Fader regola il volume d'uscita della traccia nel bilanciamento del mix",
        "Il Gain serve a spostare il suono a destra o a sinistra, mentre il Fader serve a tagliare le frequenze basse",
        "Il Fader alza la tensione Phantom a +48V, mentre il Gain spegne gli altoparlanti"
    ], 1, "Un corretto Gain Staging porta il segnale debole del microfono al livello ottimale di lavoro senza saturare l'ingresso; il Fader interviene a valle per dosare il volume nel mixaggio."),

    ("05", "q05_02", "Perché un microfono a condensatore (come il Neumann U87) richiede l'alimentazione Phantom (+48V), a differenza di un microfono dinamico a bobina mobile (come lo Shure SM58)?", [
        "Perché contiene un piccolo motore elettrico che fa ruotare la griglia metallica",
        "Perché deve polarizzare elettricamente le armature della capsula (condensatore) e alimentare il circuito elettronico interno di adattamento d'impedenza",
        "Perché deve riscaldare la voce del cantante a 48 gradi centigradi",
        "Perché un microfono a condensatore funziona solo se collegato alla rete Wi-Fi"
    ], 1, "La capsula a condensatore sfrutta la variazione di capacità elettrica tra una membrana ultrasottile e una piastra fissa polarizzata, seguita da un preamplificatore d'impedenza interno che necessita dei +48V."),

    ("05", "q05_03", "Che cos'è l'effetto di prossimità ('proximity effect') e su quali microfoni si manifesta?", [
        "È l'aumento marcato della risposta alle basse frequenze quando la sorgente sonora si avvicina a pochi centimetri da un microfono direzionale (cardioide o figura a otto)",
        "È un fischio acuto (feedback) che si verifica solo quando il cantante si trova a più di 50 metri dal microfono",
        "È un fenomeno esclusivo dei microfoni omnidirezionali puri a pressione",
        "È la cancellazione totale della voce quando due cantanti intonano la stessa nota"
    ], 0, "Nei microfoni a gradiente di pressione (direzionali, come il cardioide e il figura-8), avvicinando le labbra alla capsula le frequenze gravi vengono esaltate, rendendo la voce più calda, profonda e intima."),

    ("05", "q05_04", "Che cosa distingue un diagramma polare 'cardioide' da un diagramma polare 'omnidirezionale'?", [
        "Il cardioide cattura i suoni provenienti frontalmente e attenua fortemente quelli provenienti dal retro (180°), mentre l'omnidirezionale cattura il suono con uguale sensibilità a 360°",
        "Il cardioide registra solo il battito cardiaco umano, mentre l'omnidirezionale registra solo gli strumenti a percussione",
        "L'omnidirezionale cancella completamente il riverbero della stanza, mentre il cardioide cattura solo i suoni alle spalle del microfono",
        "Il cardioide non può funzionare in ambienti chiusi"
    ], 0, "Il cardioide è ideale per isolare una sorgente dal rumore o dal rientro posteriore, mentre l'omnidirezionale restituisce con naturalezza anche l'aria e l'acustica dell'ambiente circostante."),

    ("05", "q05_05", "Come viene creato il 'centro fantasma' (phantom center) nell'ascolto stereofonico su due diffusori (Left e Right)?", [
        "Posizionando obbligatoriamente una terza cassa acustica invisibile dietro lo schermo del computer",
        "Inviando lo stesso identico segnale con uguale livello (ILD = 0) e nello stesso istante (ITD = 0) sia al canale sinistro sia al canale destro, così che il cervello lo localizzi esattamente al centro tra le due casse",
        "Spegendo completamente l'altoparlante destro e lasciando acceso solo quello sinistro",
        "Invertendo la polarità di 180 gradi tra il canale sinistro e quello destro"
    ], 1, "Quando un suono arriva a entrambe le orecchie dai due diffusori con identica intensità e fase, il sistema uditivo binaurale ricostruisce un'immagine virtuale solida al centro del palco sonoro."),

    ("05", "q05_06", "Quali sono i quattro parametri principali che governano l'azione di un compressore dinamico?", [
        "Frequenza di taglio, Fattore di merito Q, Guadagno di banda e Filtro passa-alto",
        "Threshold (soglia d'intervento), Ratio (rapporto di riduzione), Attack (tempo d'attacco) e Release (tempo di rilascio)",
        "Pre-delay, Tempo di decadimento RT60, Diffusione e Damping delle alte frequenze",
        "Oscillatore VCO, Filtro Ladder VCF, Inviluppo ADSR e LFO"
    ], 1, "Il compressore riduce la dinamica: quando il segnale supera la Threshold, viene attenuato secondo la Ratio, intervenendo con la velocità fissata dall'Attack e tornando a riposo secondo il Release."),

    ("05", "q05_07", "Nel mixaggio professionale, perché l'equalizzazione 'sottrattiva' (attenuare le frequenze problematiche o ridondanti) è spesso preferita rispetto all'esaltazione indiscriminata?", [
        "Perché togliere risonanze fangose o frequenze inutili libera spazio ('headroom') e smaschera gli altri strumenti senza introdurre saturazione o asprezza",
        "Perché gli equalizzatori da studio non permettono fisicamente di alzare alcuna frequenza sopra lo zero",
        "Perché tagliare le frequenze sotto i 100 Hz sulla chitarra trasforma la chitarra in un organo a canne",
        "Perché l'equalizzazione sottrattiva raddoppia la durata temporale della canzone"
    ], 0, "Per evitare il mascheramento (masking) tra strumenti che occupano la stessa banda (es. cassa e basso, o chitarre e voce), scavare uno spazio con l'EQ sottrattivo rende il mix limpido e definito."),

    ("05", "q05_08", "Come nacque l'iconico suono di batteria ('gated reverb') di Phil Collins in In the Air Tonight (1981), realizzato con il produttore Hugh Padgham?", [
        "Registrando la batteria dentro una piscina vuota senza usare alcun microfono",
        "Comprimendo in modo estremo il microfono di talkback/ambiente della sala in pietra e troncando bruscamente la coda del riverbero con un Noise Gate prima che sfumasse naturalmente",
        "Campionando una drum machine Roland TR-808 a 4-bit",
        "Suonando i tamburi con spazzole di seta a venti metri dai microfoni"
    ], 1, "Il talkback della console SSL aveva un compressore violentissimo integrato: aprendo quel canale sull'ambiente della batteria e tagliandone la coda con un noise gate, nacque il celebre gated reverb degli anni Ottanta."),

    ("05", "q05_09", "Nell'album Kind of Blue (1959) di Miles Davis, registrato al Columbia 30th Street Studio di New York, come viene costruito il senso di spazio e profondità?", [
        "Attraverso l'acustica naturale dell'ex chiesa riconvertita e un bilanciamento stereo dei microfoni che colloca i musicisti in un autentico palco tridimensionale",
        "Registrando ogni strumento in una città diversa tramite internet e aggiungendo riverbero digitale",
        "Applicando un distorsore heavy metal su tutta la sezione fiati",
        "Eliminando completamente l'immagine stereo per pubblicare il disco solo su cilindro di cera"
    ], 0, "Fred Plaut e Irving Townsend catturarono l'aria e il riverbero naturale della grande sala del 30th Street Studio, disponendo tromba, sax, piano e ritmica in un equilibrio spaziale vivido."),

    ("05", "q05_10", "Quale approccio tecnico rese celebre il lavoro di Bruce Swedien nel mixaggio di Billie Jean (da Thriller, 1982, di Michael Jackson)?", [
        "Registrò l'intero album con un solo microfono omnidirezionale appeso al soffitto",
        "Isolò cassa e rullante con piattaforme e coperture dedicate per ottenere un attacco percussivo scolpito e asciutto, lasciando attorno alla voce e ai synth una serie di spazi brevi e controllati (91 mix prima della versione definitiva)",
        "Vietò l'uso di qualsiasi equalizzatore o compressore in tutto lo studio",
        "Incise tutte le tracce su un campionatore portatile a 8-bit"
    ], 1, "Swedien progettò persino una pedana in legno dedicata per la batteria e un tubo per isolare la cassa, scolpendo un groove asciutto e potentissimo che poi convergeva sul mix scelto (il celebre Mix n. 2)."),

    ("05", "q05_11", "Nella ripresa stereofonica, qual è la differenza tra una coppia coincidente 'XY' e una coppia 'ORTF'?", [
        "La coppia XY usa due capsule sovrapposte nello stesso punto (sfruttando solo le differenze d'intensità ILD), mentre la coppia ORTF distanzia le capsule di 17 cm con angolo di 110° (combinando differenze d'intensità ILD e di tempo d'arrivo ITD)",
        "La coppia XY usa 12 microfoni omnidirezionali, mentre la ORTF usa un solo microfono a carbone",
        "La coppia ORTF funziona solo in mono e non può registrare in stereo",
        "La coppia XY può essere utilizzata esclusivamente sott'acqua"
    ], 0, "La tecnica XY (coincidente) garantisce perfetta compatibilità mono perché non ha ritardi di fase tra le capsule, mentre la tecnica ORTF (17 cm / 110°, distanza simile alle orecchie umane) offre un'immagine spaziale più ampia e naturale."),

    ("05", "q05_12", "Per quale motivo storico l'album Aja (1977) degli Steely Dan, registrato con l'ingegnere del suono Roger Nichols, è considerato un vertice dell'ingegneria di studio?", [
        "Perché fu registrato in cinque minuti con un registratore a cassette tascabile",
        "Per l'ossessiva separazione acustica, l'assenza di sbavature, l'equilibrio spettrale cristallino e la selezione chirurgica delle migliori performance di decine di turnisti d'élite",
        "Perché tutti gli strumenti furono generati da un'unica onda sinusoidale pura",
        "Perché non contiene alcuna linea di basso o di batteria"
    ], 1, "Walter Becker, Donald Fagen e Roger Nichols usarono lo studio come un laboratorio di precisione assoluta, rendendo Aja il disco di riferimento utilizzato dai fonici di tutto il mondo per tarare gli impianti d'ascolto."),

    ("05", "q05_13", "Che cosa accade se in un compressore si imposta un tempo di attacco (Attack) estremamente rapido (es. < 1 millisecondo) su una traccia di rullante?", [
        "Il compressore lascia passare intatto il colpo iniziale rendendo il rullante molto più aggressivo",
        "Il compressore schiaccia immediatamente il transiente iniziale della bacchetta, attenuando la punta percussiva ('punch') e spingendo il suono più indietro nel mix",
        "Il rullante sale di intonazione di due ottave",
        "Il compressore trasforma il rullante in un riverbero da cattedrale di 10 secondi"
    ], 1, "Un Attack ultraveloce cattura e abbassa subito il picco iniziale della bacchetta; al contrario, un Attack più lento (es. 15–30 ms) lascia passare lo schiocco del transiente prima di comprimere il corpo del suono."),

    ("05", "q05_14", "Quale innovazione introdusse la console britannica Solid State Logic SSL 4000 (1979) nei grandi studi di registrazione?", [
        "Integrò un compressore e un noise gate dedicati su ogni singolo canale, un celebre compressore sul Master Bus ('bus glue') e un computer centrale per salvare e richiamare l'automazione dei fader",
        "Eliminò tutti i fader e i potenziometri sostituendoli con una tastiera di organo a canne",
        "Funzionava esclusivamente a manovella senza corrente elettrica",
        "Permetteva di mixare solo un canale mono alla volta"
    ], 0, "La console SSL 4000 rivoluzionò il suono pop/rock degli anni Ottanta mettendo dinamica completa (EQ + Compressore + Gate) su ogni singola striscia di canale e automazione computerizzata sui fader."),

    ("05", "q05_15", "Quale tra queste affermazioni sui quattro strumenti fondamentali del mixaggio (Volume, Panning, EQ, Compressione/Spazio) è corretta?", [
        "Il Panning serve a modificare l'intonazione di un cantante stonato di tre semitoni",
        "Il riverbero serve a eliminare completamente il senso di profondità e a rendere il suono piatto contro le casse",
        "L'equalizzatore serve esclusivamente a rallentare i BPM di una traccia di batteria",
        "Il compressore serve a spostare un segnale dal canale sinistro al canale destro"
    ], 4, "Nessuna delle quattro risposte precedenti è corretta: il Volume e il Riverbero gestiscono la profondità avanti/indietro, il Panning gestisce la posizione sinistra/destra, l'EQ il bilanciamento in frequenza dall'alto in basso e il Compressore la stabilità dinamica."),

    # ==================== CAPITOLO 06 (15 domande) ====================
    ("06", "q06_01", "Qual è la particolarità esecutiva del Theremin, inventato dal fisico russo Lev Termen nel 1920?", [
        "Si suona percuotendo barre di metallo con martelletti di legno",
        "È l'unico strumento che si suona senza alcun contatto fisico, muovendo le mani nel campo elettromagnetico di due antenne che controllano rispettivamente l'altezza e il volume",
        "Utilizza nastri magnetici preregistrati azionati da una tastiera a 88 tasti",
        "Funziona esclusivamente leggendo schede perforate in cartone"
    ], 1, "Nel Theremin la capacità elettrica del corpo dell'esecutore altera la frequenza di un oscillatore radio (battimento eterodina): una mano controlla l'intonazione e l'altra l'ampiezza."),

    ("06", "q06_02", "Come produceva i suoi suoni orchestrali (flauti, archi, cori) il Mellotron Mk II, celebre per l'introduzione di Strawberry Fields Forever (1967)?", [
        "Tramite un processore digitale a 32-bit con memoria flash",
        "Era un campionatore elettromeccanico analogico: sotto ogni tasto scorreva una striscia fisica di nastro magnetico lunga circa 8 secondi con la registrazione reale di uno strumento acustico",
        "Attraverso tre oscillatori digitali in modulazione di frequenza (FM)",
        "Soffiando aria compressa dentro tubi di vetro"
    ], 1, "Premendo un tasto del Mellotron, un capstan trascinava un nastro magnetico reale contro una testina di lettura per un massimo di ~8 secondi; rilasciando il tasto, una molla riavvolgeva la striscia."),

    ("06", "q06_03", "Qual è la filosofia progettuale della 'sintesi sottrattiva' (East Coast) sviluppata da Bob Moog?", [
        "Partire da un'onda ricca di armoniche generata da un oscillatore (VCO, es. dente di sega o quadra), scolpirne il timbro tagliando le frequenze con un filtro (VCF) e modellarne l'evoluzione nel tempo tramite un amplificatore (VCA) guidato da un generatore d'inviluppo (ADSR)",
        "Sommare manualmente 500 onde sinusoidali pure prive di qualsiasi filtro",
        "Registrare il suono di un pianoforte a coda con un microfono a carbone",
        "Trasmettere file testo via rete telefonica senza produrre alcun suono"
    ], 0, "Come uno scultore che toglie marmo da un blocco grezzo, la sintesi sottrattiva parte da un'onda armonicamente densa (VCO) e la scolpisce tramite il filtro passa-basso (VCF Ladder a 24 dB/ottava) e l'inviluppo (VCA/ADSR)."),

    ("06", "q06_04", "Che cosa distingueva la scuola 'West Coast' di Don Buchla (Buchla 100) dalla scuola 'East Coast' di Bob Moog?", [
        "Buchla progettò esclusivamente chitarre acustiche in legno per la musica folk",
        "Buchla rifiutò la tastiera pianistica tradizionale a favore di superfici tattili capacitive e sequencer, preferendo generare timbri complessi partendo da onde semplici arricchite per modulazione e piegatura d'onda (wavefolding / sintesi additiva-modulare)",
        "Buchla costruiva solo microfoni dinamici per concerti rock",
        "I sintetizzatori di Buchla funzionavano a vapore senza elettricità"
    ], 1, "Mentre Moog adottò la tastiera tradizionale per dialogare con i musicisti classici e pop (come Wendy Carlos in Switched-On Bach), Buchla a San Francisco puntò all'esplorazione sperimentale senza tastiera."),

    ("06", "q06_05", "Che cosa indicano le quattro fasi A-D-S-R di un generatore d'inviluppo in un sintetizzatore?", [
        "Amplificazione, Distorsione, Saturazione e Riverbero",
        "Attack (tempo di salita iniziale), Decay (decadimento iniziale), Sustain (livello mantenuto finché il tasto resta premuto) e Release (tempo di estinzione dopo il rilascio del tasto)",
        "Altezza, Durata, Spazio e Ritmo",
        "Analogico, Digitale, Seriale e Radiofonico"
    ], 1, "L'inviluppo ADSR modella la vita dinamica (o l'apertura del filtro) di una nota dall'istante in cui il tasto viene premuto (Attack, Decay, Sustain) fino a quando viene rilasciato (Release)."),

    ("06", "q06_06", "Quale strumento del 1970 rese finalmente portatile sul palco la potenza dei grandi sintetizzatori modulari da parete, diventando il protagonista degli assoli dei Pink Floyd in Wish You Were Here?", [
        "Il Minimoog Model D (con 3 oscillatori, filtro Ladder a 24 dB/oct, architettura pre-cablata senza cavi volanti e ruote Pitch/Modulation)",
        "Il Fairlight CMI a doppio monitor CRT",
        "L'organo a ruote foniche Hammond B-3 da 190 chilogrammi",
        "Il fonografo a cilindro di Edison"
    ], 0, "Il Minimoog Model D (1970) racchiuse in una valigetta in legno a 44 tasti tre oscillatori e il leggendario filtro Moog pre-cablati, permettendo a tastieristi come Richard Wright e Keith Emerson di suonare linee soliste espressive."),

    ("06", "q06_07", "Per quale motivo il brano I Feel Love (1977) di Donna Summer, prodotto a Monaco da Giorgio Moroder e Pete Bellotte, rappresenta una pietra miliare della musica contemporanea?", [
        "Perché fu l'ultimo brano della storia registrato con una tromba acustica meccanica",
        "Perché sostituì l'intera orchestra disco tradizionale con una linea di basso ipnotica generata da un sintetizzatore modulare Moog pilotato da un sequencer sincronizzato, fondando la dance elettronica moderna",
        "Perché fu suonato unicamente da quattro violoncelli acustici senza percussioni",
        "Perché utilizzava l'Auto-Tune sulla voce di un coro gregoriano"
    ], 1, "Come riconobbe Brian Eno ('Ho sentito il suono del futuro'), Moroder agganciò il sequencer del Moog a una pulsazione implacabile, aprendo la strada a synth-pop, techno e house."),

    ("06", "q06_08", "Su quale principio di sintesi si basa lo Yamaha DX7 (1983), ideato a partire dalle ricerche di John Chowning a Stanford?", [
        "Sulla sintesi a Modulazione di Frequenza (FM) digitale, in cui un oscillatore 'modulante' (Modulator) fa vibrare ad altissima velocità la frequenza di un oscillatore 'portante' (Carrier), generando timbri cristallini, metallici e percussivi",
        "Sulla lettura meccanica di nastri magnetici da 1/4 di pollice",
        "Sul passaggio di corrente attraverso valvole termoioniche riscaldate a 300 gradi",
        "Sulla percussione fisica di corde in acciaio tramite martelletti in feltro"
    ], 0, "La sintesi FM digitale a 6 operatori dello Yamaha DX7 produsse i celebri timbri di piano elettrico (E. PIANO 1), campane, marimbe e bassi slap che hanno dominato il pop degli anni Ottanta."),

    ("06", "q06_09", "Che cosa trasmette un cavo o una connessione MIDI (Musical Instrument Digital Interface, 1983)?", [
        "Un segnale audio analogico ad alta tensione pronto per gli altoparlanti",
        "Esclusivamente messaggi numerici di controllo e istruzioni esecutive (quale nota è stata premuta, con quale velocità/forza, per quanto tempo, movimenti di pedali e clock), e MAI il suono audio",
        "Immagini video ad alta definizione per i maxischermi dei concerti",
        "Corrente alternata a 220 Volt per alimentare gli amplificatori"
    ], 1, "Come una moderna 'partitura elettronica istantanea', il protocollo MIDI trasmette solo dati di evento (Note On, Note Off, Velocity, Control Change); il suono dipende interamente dal sintetizzatore che li riceve."),

    ("06", "q06_10", "Quale vantaggio pratico immediato offre registrare una performance su una traccia MIDI anziché su una traccia audio?", [
        "Si può cambiare successivamente lo strumento/timbro, correggere singole note sbagliate, trasporre la tonalità o cambiare il tempo (BPM) senza introdurre alcuna distorsione o degrado sonoro",
        "Il cavo MIDI registra automaticamente anche la voce del cantante che parla nella stanza",
        "Il file MIDI occupa centinaia di Gigabyte per ogni secondo di musica",
        "Non è necessario avere alcun sintetizzatore o computer per ascoltare un cavo MIDI scollegato"
    ], 0, "Poiché i dati MIDI sono istruzioni numeriche e non forme d'onda fissate, il musicista può modificare la partitura, il tempo o il generatore sonoro in qualsiasi momento."),

    ("06", "q06_11", "Come funziona l'organo Hammond (1935) progettato da Laurens Hammond?", [
        "È uno strumento elettromeccanico basato su ruote foniche dentate metalliche (tonewheels) che ruotano davanti a pick-up elettromagnetici, spesso abbinato all'altoparlante rotante Leslie",
        "È un sintetizzatore digitale FM programmabile via touchscreen",
        "È un organo a canne alimentato da mantici ad acqua",
        "È un campionatore a 12-bit con floppy disk da 3,5 pollici"
    ], 0, "Le 91 ruote dentate dell'Hammond generano sinusoidi elettromagnetiche combinabili tramite le 'drawbars' (tiranti armonici), il cui suono prende vita spaziale grazie all'effetto Doppler delle trombe rotanti del cabinet Leslie."),

    ("06", "q06_12", "Quale grande sintetizzatore polifonico analogico fu utilizzato da Vangelis per scolpire le celebri atmosfere sinfoniche ed espressive della colonna sonora di Blade Runner (1982)?", [
        "Lo Yamaha CS-80 (celebre per la tastiera sensibile al aftertouch polifonico e per il controllo espressivo a nastro)",
        "Il grammofono a manovella Berliner del 1887",
        "L'E-mu SP-1200 a 12-bit",
        "Il Fonautografo di Scott de Martinville"
    ], 0, "Lo Yamaha CS-80 (da circa 100 kg) permetteva a Vangelis di piegare il timbro e il vibrato su ogni singola nota di un accordo grazie all'aftertouch polifonico."),

    ("06", "q06_13", "Che cosa accade in un filtro passa-basso Moog (VCF Ladder) quando si alza al massimo il parametro di 'Resonance' (o Emphasis)?", [
        "Il filtro enfatizza un picco stretto di frequenze proprio attorno al punto di taglio (Cutoff), rendendo il suono acido e pungente fino a entrare in auto-oscillazione generando una sinusoide pura",
        "Il sintetizzatore si spegne automaticamente per risparmio energetico",
        "Vengono eliminate tutte le frequenze basse sotto i 1.000 Hz",
        "Il tempo del sequencer raddoppia istantaneamente"
    ], 0, "La risonanza reinvia parte dell'uscita del filtro all'ingresso (feedback), creando quel caratteristico 'miagolio' o fischio armonico sul punto di Cutoff mentre si muove la manopola."),

    ("06", "q06_14", "In On the Run (da The Dark Side of the Moon, 1973), quale strumento utilizzarono i Pink Floyd per generare la celebre sequenza elettronica in corsa?", [
        "Il sintetizzatore portatile a matrice di spinotti EMS Synthi AKS, il cui sequencer interno fu accelerato e modulato in tempo reale",
        "Un clavicembalo barocco costruito da Bartolomeo Cristofori",
        "Un plug-in VST aperto dentro Ableton Live",
        "Un coro di 40 monaci benedettini registrati con un cilindro di cera"
    ], 0, "I Pink Floyd inserirono una sequenza di 8 note nel sequencer del sintetizzatore britannico in valigetta EMS Synthi AKS, accelerandola a 165 BPM e muovendo i controlli del filtro."),

    ("06", "q06_15", "Quale tra queste affermazioni sul protocollo MIDI e sui sintetizzatori è corretta?", [
        "Un cavo MIDI trasporta direttamente l'onda sonora analogica registrata da un microfono a condensatore",
        "Il Mellotron Mk II del 1964 fu il primo sintetizzatore digitale basato sulla sintesi FM di John Chowning",
        "Il Theremin del 1920 richiede di premere con forza una tastiera in avorio a 88 tasti pesati",
        "Lo Yamaha DX7 del 1983 funziona mediante 88 strisce di nastro magnetico riavvolte da molle meccaniche"
    ], 4, "Nessuna delle quattro risposte precedenti è corretta: il MIDI trasporta solo comandi numerici (non audio), il Mellotron usa nastri magnetici (non FM), il Theremin si suona senza contatto e il DX7 è un synth digitale FM."),

    # ==================== CAPITOLO 07 (15 domande) ====================
    ("07", "q07_01", "In quale contesto musicale e geografico nacquero tra il 1968 e i primi anni Settanta le tecniche del remix, del 'dubplate' e dell'uso della console di mixaggio come strumento performativo?", [
        "Nella cultura dei Sound System di Kingston, in Giamaica, con la nascita del Dub e pionieri come King Tubby e Lee 'Scratch' Perry",
        "Nei conservatori di musica sinfonica di Vienna alla fine dell'Ottocento",
        "Nei laboratori informatici della Silicon Valley negli anni Duemila",
        "Negli studi televisivi di Berlino Est durante gli anni Cinquanta"
    ], 0, "A partire dall'intuizione di Rudolph Redwood (1968) e dal lavoro di King Tubby e Lee 'Scratch' Perry a Kingston, il Dub svuotava le tracce vocali per far emergere basso, batteria, riverberi a molla e tape delay scolpiti dal vivo sul mixer."),

    ("07", "q07_02", "Quale tecnica inventò DJ Kool Herc l'11 agosto 1973 durante lo storico block party al 1520 di Sedgwick Avenue nel Bronx?", [
        "Il 'Merry-Go-Round': usare due copie identiche dello stesso disco in vinile su due giradischi per isolare e ripetere in continuità solo i pochi secondi dell'interludio percussivo ('breakbeat')",
        "La programmazione in linguaggio C++ di plug-in di riverbero convoluzionale",
        "La stampa tipografica a caratteri mobili delle partiture rinascimentali",
        "L'incisione acustica su cilindro di stagnola"
    ], 0, "Mettendo due copie dello stesso funk record (come Apache o i brani di James Brown) su due piatti e passando dall'uno all'altro col crossfader, Kool Herc trasformò un break di 15 secondi in un tappeto ritmico infinito per i ballerini (b-boys) e gli MC."),

    ("07", "q07_03", "In che cosa consisteva la 'Quick Mix Theory' perfezionata da Grandmaster Flash?", [
        "Nel suonare il giradischi a occhi bendati senza usare le cuffie",
        "Nell'uso scientifico del preascolto in cuffia (cueing), di segni visivi sull'etichetta del vinile e del tocco diretto delle dita sul disco per mettere a tempo e concatenare i break con precisione al centesimo di secondo",
        "Nel fondere insieme due dischi in gommalacca dentro un forno ad alta temperatura",
        "Nel registrare un album intero senza mai accendere gli amplificatori"
    ], 1, "Grandmaster Flash trasformò il giradischi in uno strumento musicale di precisione assoluta, calcolando i giri all'indietro (backspin) e inventando il cutting e il punch phrasing."),

    ("07", "q07_04", "Perché i produttori hip-hop degli anni Ottanta e Novanta campionavano i vecchi vinili facendoli girare a 45 giri (+12 semitoni circa) dentro l'E-mu SP-1200, per poi abbassarli di intonazione dentro la macchina?", [
        "Perché l'SP-1200 aveva solo 10 secondi di memoria totale: registrando il disco accelerato occupavano metà memoria, e rallentandolo poi nel campionatore a 12-bit/26.040 Hz ottenevano un timbro scuro, croccante e ricco di aliasing",
        "Perché i giradischi dell'epoca non possedevano più la velocità a 33 giri",
        "Perché volevano che tutte le voci suonassero acute come personaggi dei cartoni animati nel mix finale",
        "Perché a 45 giri la puntina non toccava il solco del vinile"
    ], 0, "Il celebre 'trucco dei 45 giri' raddoppiava il tempo utile nei soli 10 secondi di RAM dell'SP-1200 e, riportando giù il pitch dentro i convertitori a 12-bit, aggiungeva quella grana ruvida ('crunch') che ha definito il suono Boom-Bap."),

    ("07", "q07_05", "Qual è il significato del termine 'Chopping' nella produzione basata sul campionamento (come in Mass Appeal dei Gang Starr prodotto da DJ Premier)?", [
        "Lasciare scorrere per quattro minuti una canzone intera di un altro artista senza modificarla",
        "Sezionare (affettare) un campione audio in piccoli frammenti isolati, assegnarli ai 16 pad in gomma del campionatore (MPC/SP-1200) e risuonarli in un ordine melodico e ritmico completamente nuovo",
        "Tagliare fisicamente con le forbici il cavo d'alimentazione del mixer",
        "Eliminare tutte le frequenze basse sotto i 200 Hz dal master finale"
    ], 1, "Con il chopping il produttore smonta il campione originale in singole note o colpi percussivi sui pad, ricomponendoli come farebbe un musicista su una tastiera o una batteria."),

    ("07", "q07_06", "Quale rivoluzione ritmica introdusse J Dilla (James Dewitt Yancey) lavorando sull'Akai MPC3000 fino al suo album capolavoro Donuts (2006)?", [
        "Attivò sempre la quantizzazione rigida al 100% su quarti di nota",
        "Disattivò la correzione automatica della griglia (quantizzazione), suonando i pad a mano libera e spostando di pochi millisecondi cassa, rullante e charleston per creare un groove 'umano', elastico e apparentemente fuori asse ('Dilla Time')",
        "Sostituì tutti i campioni di batteria con il suono di un metronomo meccanico",
        "Suonò tutti i brani a 300 BPM senza usare alcuna cassa"
    ], 1, "Togliendo la quantizzazione sull'MPC3000, J Dilla combinò anticipi e ritardi micro-temporali tra gli elementi del beat, inventando una nuova concezione del tempo ritmico adottata poi anche dai batteristi jazz e neo-soul dal vivo."),

    ("07", "q07_07", "In Fight the Power (1989) dei Public Enemy, come viene utilizzato il campionamento dal team di produzione The Bomb Squad?", [
        "Usando un unico campione di pianoforte classico in sottofondo a volume bassissimo",
        "Stratificando decine di micro-frammenti sonori, sirene, discorsi, fiati funk dissonanti e batterie fino a costruire un densissimo collage sonoro ('muro del suono' hip-hop) ad alto impatto politico",
        "Registrando un'orchestra d'archi barocca in una chiesa di campagna",
        "Impiegando esclusivamente onde sinusoidali pure generate da un oscillatore di laboratorio"
    ], 1, "La Bomb Squad (Hank Shocklee, Keith Shocklee, Eric 'Vietnam' Sadler) sovrappose decine di campioni eterogenei come nella Musique Concrète, creando un paesaggio urbano abrasivo e potente."),

    ("07", "q07_08", "Dal punto di vista del diritto d'autore (Sample Clearance), qual è la differenza tra 'Campionamento diretto' (Sampling) e 'Interpolazione' (Replay)?", [
        "Non esiste alcuna differenza legale: qualsiasi brano pubblicato prima del 2020 è di pubblico dominio gratuito",
        "Il campionamento usa il frammento audio originale e richiede due licenze (Master dalla casa discografica + Composizione dall'editore), mentre l'interpolazione fa risuonare da zero la melodia/linea da nuovi musicisti e richiede solo la licenza sulla Composizione",
        "L'interpolazione consiste nel rubare i nastri fisici dagli archivi della casa discografica",
        "Il campionamento diretto richiede l'autorizzazione scritta del costruttore dei microfoni"
    ], 1, "Ogni traccia registrata ha due diritti: quello sulla registrazione fonografica (Master) e quello sulla scrittura musicale (Publishing). Risuonando la parte (come il basso di Good Times degli Chic in Rapper's Delight) si evita l'uso del Master originale."),

    ("07", "q07_09", "Quale brano del 1970 di James Brown contiene l'assolo di batteria di 20 secondi suonato da Clyde Stubblefield che è diventato il breakbeat più campionato della storia della musica?", [
        "Funky Drummer",
        "Strawberry Fields Forever",
        "Vesti la giubba",
        "Believe"
    ], 0, "Al minuto 5:21 di Funky Drummer (1970), James Brown chiede alla band di fermarsi per dare a Clyde Stubblefield lo spazio di un break solista le cui ghost-note sul rullante hanno alimentato migliaia di dischi hip-hop, pop ed elettronici."),

    ("07", "q07_10", "Qual è la differenza tra il cambio di velocità tradizionale (come su nastro o vinile) e l'algoritmo digitale di 'Time-Stretching'?", [
        "Nel dominio analogico cambiare la velocità cambia inevitabilmente anche l'intonazione (pitch), mentre il Time-Stretching digitale permette di rallentare o accelerare la durata di un campione mantenendo invariata la sua intonazione originale",
        "Il Time-Stretching digitale distrugge il file audio dopo un solo ascolto",
        "Il cambio di velocità su vinile non altera mai l'intonazione della voce",
        "Il Time-Stretching funziona solo sui grammofoni a manovella del 1887"
    ], 0, "Suddividendo l'audio in micro-grani o finestre spettrali, il Time-Stretching sgancia la variabile Tempo dalla variabile Pitch, permettendo di adattare qualsiasi loop ai BPM del brano senza scordarlo."),

    ("07", "q07_11", "Che cosa rappresentò il Fairlight CMI (Computer Musical Instrument), presentato in Australia nel 1979 da Peter Vogel e Kim Ryrie?", [
        "Un giradischi economico venduto nei supermercati a meno di 20 dollari",
        "La prima grande workstation digitale di campionamento dotata di doppio monitor verde e penna ottica (lightpen) per disegnare le forme d'onda, usata da pionieri come Peter Gabriel, Kate Bush e Herbie Hancock",
        "Un microfono dinamico da palco per cantanti punk",
        "Un amplificatore valvolare per chitarra elettrica"
    ], 1, "Pur costando quanto un appartamento, il Fairlight CMI introdusse nel 1979 il campionamento digitale su schermo con lightpen e il sequencer testuale Page R."),

    ("07", "q07_12", "Chi progettò nel 1988 insieme alla giapponese Akai la celebre workstation MPC60 (MIDI Production Center), dotata di 16 pad in gomma sensibili alla dinamica e di un leggendario swing ritmico?", [
        "Roger Linn (già creatore della drum machine LinnDrum)",
        "Bartolomeo Cristofori",
        "Guido d'Arezzo",
        "Emile Berliner"
    ], 0, "Roger Linn disegnò l'ergonomia dei 16 pad 4x4 e l'algoritmo di 'Swing' percentuale dell'Akai MPC60 (e poi dell'MPC3000), trasformando una macchina da studio in un vero strumento ritmico espressivo."),

    ("07", "q07_13", "Che cosa fece il produttore Danger Mouse nel 2004 con l'esperimento concettuale The Grey Album?", [
        "Registrò due ore di silenzio assoluto in una camera anecoica",
        "Realizzò un 'mashup' integrale fondendo le tracce vocali a cappella del Black Album del rapper Jay-Z con basi costruite esclusivamente campionando e affettando il White Album dei Beatles",
        "Suonò l'intero repertorio di Johann Sebastian Bach su un flauto paleolitico in osso",
        "Pubblicò il primo disco inciso su filo d'acciaio magnetico"
    ], 1, "The Grey Album dimostrò la potenza creativa del mashup digitale e divenne il caso simbolo del dibattito contemporaneo sul copyright e sul riuso trasformativo nell'era di Internet."),

    ("07", "q07_14", "Quali sono le 4 operazioni fondamentali del laboratorio di campionamento illustrate nelle demo audio del Capitolo 07?", [
        "1) Taglio e fade (isolare il frammento senza clic); 2) Velocità e time-stretch; 3) Loop e chopping sui pad; 4) Griglia, swing e variazioni micro-ritmiche",
        "1) Fusione della ghisa; 2) Taglio dell'abete; 3) Verniciatura a spirito; 4) Accordatura dei piroli",
        "1) Stampa dei righi; 2) Stampa delle note; 3) Stampa dei capilettera; 4) Rilegatura in cuoio",
        "1) Soffiatura del vetro; 2) Svuotamento della valvola; 3) Saldatura del catodo; 4) Polarizzazione di griglia"
    ], 0, "Le 4 fasi del laboratorio di sampling partono dall'estrazione pulita (trim/fade agli zero-crossing), passano per l'adattamento di pitch/tempo, lo slicing/chopping sui pad e infine la costruzione del groove con lo swing."),

    ("07", "q07_15", "Quale tra queste affermazioni sull'E-mu SP-1200 (1987) è storicamente e tecnicamente corretta?", [
        "Offriva 4 Terabyte di memoria interna e campionava a 32-bit / 192 kHz",
        "Era un microfono a nastro progettato per registrare le orchestre sinfoniche della BBC",
        "Fu costruito nel 1720 a Firenze per la corte di Ferdinando de' Medici",
        "Non possedeva alcun tasto o pad e funzionava solo tramite comandi vocali"
    ], 4, "Nessuna delle quattro risposte precedenti è corretta: l'E-mu SP-1200 era un campionatore ritmico a 12-bit / 26.040 Hz con circa 10 secondi di memoria totale, divenuto il cuore del suono hip-hop Golden Age."),

    # ==================== CAPITOLO 08 (15 domande) ====================
    ("08", "q08_01", "Che cosa stabilisce il teorema del campionamento di Nyquist-Shannon nella conversione dall'analogico al digitale (A/D)?", [
        "Che per catturare correttamente un segnale senza distorsioni (aliasing), la frequenza di campionamento deve essere almeno il doppio della frequenza massima presente nel suono che si vuole registrare",
        "Che la frequenza di campionamento deve essere sempre inferiore a 100 Hz",
        "Che un file audio digitale non può mai superare la durata di 3 minuti",
        "Che il volume di una registrazione dipende esclusivamente dal colore del cavo USB"
    ], 0, "Poiché l'udito umano arriva fino a circa 20.000 Hz, lo standard del Compact Disc è stato fissato a 44.100 campioni al secondo (44,1 kHz), ossia poco più del doppio di 20 kHz."),

    ("08", "q08_02", "Nella conversione audio digitale PCM, che cosa determina la 'Risoluzione in bit' (Bit Depth, es. 16-bit o 24-bit)?", [
        "La velocità in BPM a cui scorre il brano musicale",
        "La precisione con cui viene misurata l'ampiezza (il volume) di ciascun campione, determinando la gamma dinamica disponibile e il livello del rumore di quantizzazione (circa 6 dB per ogni bit, ossia ~96 dB a 16-bit e ~144 dB a 24-bit)",
        "La frequenza più acuta registrabile dal microfono",
        "La lunghezza fisica in metri del cavo collegato alle cuffie"
    ], 1, "Mentre la frequenza di campionamento (Sample Rate) fissa l'asse orizzontale del tempo/frequenza, la profondità in bit (Bit Depth) fissa la scala verticale dei livelli di volume (65.536 gradini a 16-bit, oltre 16,7 milioni a 24-bit)."),

    ("08", "q08_03", "Che cos'è il fenomeno del 'Bitcrushing' sperimentabile nel simulatore del Capitolo 08?", [
        "La riduzione intenzionale della risoluzione in bit (ad esempio da 16-bit a 8-bit o 4-bit), che riduce i gradini di volume disponibili trasformando la coda morbida del suono in una grana ruvida e scalettata (errore di quantizzazione)",
        "La rottura meccanica dell'hard disk del computer dovuta a un calo di tensione",
        "L'aggiunta di un riverbero orchestrale da sala da concerto",
        "L'allineamento automatico del tempo di due tracce di batteria"
    ], 0, "Scendendo a risoluzioni molto basse (8-bit o 4-bit), la forma d'onda diventa una scalinata grossolana e il rumore di quantizzazione emerge come una distorsione timbrica usata creativamente nella musica elettronica e lo-fi."),

    ("08", "q08_04", "Che cosa accade quando in una scheda audio digitale si riduce o si aumenta la dimensione del 'Buffer' di memoria (es. da 64 a 1024 campioni)?", [
        "Un buffer piccolo (64–128 campioni) riduce al minimo il ritardo (latenza) mentre si canta o si suona dal vivo ma richiede più sforzo alla CPU; un buffer ampio (512–1024 campioni) alleggerisce la CPU durante il mixaggio ma introduce un ritardo percepibile",
        "Il buffer modifica automaticamente il testo della canzone traducendolo in inglese",
        "Un buffer ampio a 1024 campioni cancella tutte le tracce di batteria dal progetto",
        "La dimensione del buffer regola la tensione Phantom da +12V a +48V"
    ], 0, "In fase di registrazione si usa un buffer basso per non sentire la propria voce in ritardo nelle cuffie (latenza); in fase di mixaggio con decine di plug-in si alza il buffer per dare respiro al processore."),

    ("08", "q08_05", "Quale rivoluzione portò nel 1996 l'introduzione dello standard VST (Virtual Studio Technology) da parte di Steinberg in Cubase?", [
        "Permise di far girare compressori, equalizzatori, riverberi e interi sintetizzatori (VSTi) come software nativi direttamente dentro il processore del computer, senza più bisogno di possedere armadi di costosi apparecchi hardware",
        "Obbligò tutti gli studi di registrazione a tornare ai cilindri di cera di Edison",
        "Eliminò la possibilità di usare il mouse e lo schermo nei computer musicali",
        "Limitò la registrazione digitale a un solo secondo di audio monofonico"
    ], 0, "Con lo standard VST (1996), un intero studio pieno di rack, compressori valvolari e sintetizzatori storici divenne caricabile in decine di istanze dentro un comune computer portatile ('In-The-Box')."),

    ("08", "q08_06", "Da quale campo scientifico proveniva l'algoritmo matematico (autocorrelazione) utilizzato dall'ingegnere Andy Hildebrand per creare Antares Auto-Tune nel 1997?", [
        "Dalla geofisica e dall'esplorazione sismica per la ricerca di giacimenti petroliferi sottomarini",
        "Dalla botanica medievale per la classificazione delle erbe officinali",
        "Dalla metallurgia pesante per la fusione delle campane in bronzo",
        "Dall'astronomia ottica per la lucidatura delle lenti dei telescopi"
    ], 0, "Andy Hildebrand lavorava nell'analisi di onde acustiche sismiche per l'industria petrolifera (Exxon/Landmark) prima di applicare l'autocorrelazione al rilevamento istantaneo del pitch della voce umana."),

    ("08", "q08_07", "Come fu ottenuto nel 1998 in Believe di Cher il celebre 'effetto robotico' a gradini sulla voce, trasformando uno strumento di correzione invisibile in un nuovo timbro espressivo?", [
        "Impostando il parametro di 'Retune Speed' (velocità di correzione) dell'Auto-Tune sul valore estremo di zero millisecondi (0 ms), costringendo la voce a saltare istantaneamente da una nota all'altra senza alcun vibrato o portamento naturale",
        "Facendo cantare Cher dentro un tubo di gomma immerso nell'acqua",
        "Rallentando un nastro magnetico da 30 a 3 pollici al secondo",
        "Sostituendo la voce di Cher con un sintetizzatore analogico del 1964"
    ], 0, "I produttori Mark Taylor e Brian Rawling portarono a zero la velocità d'intervento (Retune Speed = 0): l'Auto-Tune annullò ogni transizione naturale tra le note, inaugurando una delle firme vocali più influenti degli ultimi trent'anni."),

    ("08", "q08_08", "In quale modo artisti come Kanye West (nell'album 808s & Heartbreak, 2008, con il brano Heartless) e T-Pain hanno ridefinito l'uso dell'Auto-Tune?", [
        "Usandolo non per nascondere un errore d'intonazione, ma come una vera e propria maschera timbrica ed emotiva dichiarata, capace di esprimere fragilità, alienazione o un colore vocale sintetico",
        "Usandolo esclusivamente per accordare i timpani delle orchestre sinfoniche",
        "Tenendolo sempre spento per registrare solo in acustico senza microfoni",
        "Usandolo per convertire i file MP3 in partiture stampate su pergamena"
    ], 0, "Come dimostrato anche dal concerto acustico NPR Tiny Desk di T-Pain (2014), l'Auto-Tune è stato scelto come un vero effetto strumentale sulla voce (al pari del wah-wah o del distorsore sulla chitarra elettrica)."),

    ("08", "q08_09", "Che cosa dimostra il caso studio di Billie Eilish e di suo fratello Finneas O'Connell (When We All Fall Asleep, Where Do We Go? e il singolo bad guy, 2019)?", [
        "Che per vincere i Grammy Awards oggi è obbligatorio affittare una sala orchestrale da 500 metri quadrati con 100 tecnici del suono",
        "Che grazie alle DAW moderne (Logic Pro), a un'interfaccia audio, a un microfono a condensatore e a una grande sensibilità d'ascolto, una produzione realizzata in una piccola camera da letto ('Bedroom Pop') può raggiungere il vertice mondiale trasformando l'intimità domestica in cifra stilistica",
        "Che la voce umana non viene più utilizzata nella musica pop contemporanea",
        "Che è impossibile registrare un disco in casa senza possedere almeno quattro registratori a nastro Studer J37"
    ], 1, "Finneas e Billie Eilish hanno trasformato la piccola stanza domestica in un vantaggio creativo: invece di imitare un grande salone, hanno valorizzato una voce vicinissima, sussurrata, asciutta e stratificata in decine di tracce armoniche."),

    ("08", "q08_10", "Quale innovazione strutturale distinse Ableton Live (2001) dalle DAW tradizionali nate sul modello del registratore a nastro lineare?", [
        "La 'Session View' (vista a griglia non lineare di clip) combinata con il 'Elastic Audio / Warping' in tempo reale, che permette di lanciare e combinare dal vivo loop e brani a velocità diverse mantenendoli sempre sincronizzati ai BPM del progetto",
        "L'impossibilità di usare qualsiasi file audio o strumento MIDI",
        "L'obbligo di salvare i progetti esclusivamente su cilindri di stagnola",
        "La rimozione completa dello schermo grafico a favore del codice binario su carta"
    ], 0, "Ideato a Berlino da musicisti elettronici (Gerhard Behles e Robert Henke), Ableton Live ha abbattuto il confine tra software di produzione in studio e strumento per l'esibizione dal vivo."),

    ("08", "q08_11", "Che cos'è il 'Comping' vocale all'interno di una moderna DAW (come Pro Tools, Logic o Ableton Live)?", [
        "La costruzione della traccia vocale definitiva selezionando con il mouse le migliori frasi, parole o sillabe da diverse registrazioni (take) sovrapposte, con dissolvenze incrociate invisibili",
        "La distruzione fisica del microfono al termine del concerto",
        "La compressione di un file WAV in un file di testo ASCII",
        "L'accordatura meccanica delle corde del pianoforte tramite chiave a T"
    ], 0, "Ciò che sul nastro magnetico richiedeva ore di tagli rischiosi con la lametta (splicing), nel digitale diventa il 'comping' non distruttivo: in pochi secondi si assembla una performance vocale perfetta combinando il meglio di decine di take."),

    ("08", "q08_12", "Che cosa si verifica nel campionamento digitale se un segnale contiene frequenze superiori alla metà della frequenza di campionamento (frequenza di Nyquist, f_s / 2) e non viene filtrato?", [
        "Si verifica l''Aliasing': le frequenze troppo alte non vengono semplicemente perse, ma 'rimbalzano' all'indietro nello spettro udibile sotto forma di false frequenze spurie inarmoniche",
        "Il computer aumenta automaticamente la memoria RAM installata",
        "Il suono si trasforma in una melodia gregoriana perfettamente intonata",
        "Il volume del brano raddoppia a ogni secondo"
    ], 0, "Come le ruote di un'auto riprese da una telecamera che sembrano girare all'indietro (effetto stroboscopico), le frequenze oltre il limite di Nyquist generano artefatti spettrali detti aliasing."),

    ("08", "q08_13", "Come ha realizzato Fatboy Slim (Norman Cook) il montaggio vertiginoso di The Rockafeller Skank (1998)?", [
        "Suonando una chitarra classica da solo davanti a un unico microfono a nastro",
        "Combinando campionatori hardware e editing digitale su computer (Atari/Creator e audio digitale) per tagliare, ripetere, accelerare al millimetro e ricomporre un mosaico travolgente di campioni rock, surf, archi e voci",
        "Registrando una banda militare in marcia su un cilindro Edison del 1880",
        "Usando esclusivamente una partitura grafica senza mai ascoltare il risultato"
    ], 1, "In The Rockafeller Skank l'editing non distruttivo sullo schermo diventa composizione pura: gli stuttering vocali ('Right about now...'), i rallentamenti estremi e le ripartenze sono scolpiti al singolo millisecondo."),

    ("08", "q08_14", "Quale sistema lanciato nel 1991 da Digidesign ha definito per decenni lo standard professionale della registrazione multitraccia digitale su computer negli studi di tutto il mondo?", [
        "Pro Tools",
        "Il Fonautografo",
        "Il Mellotron Mk II",
        "L'Harmonice Musices Odhecaton A"
    ], 0, "Digidesign Pro Tools (1991, evoluzione di Sound Tools del 1989) ha sostituito nei grandi studi i registratori multitraccia a nastro da 2 pollici, offrendo editing non distruttivo su schermo e integrazione DSP."),

    ("08", "q08_15", "Quale tra queste affermazioni sull'audio digitale e sulle DAW contemporanee è corretta?", [
        "Per il teorema di Nyquist-Shannon, per registrare frequenze fino a 20.000 Hz basta campionare a 10 campioni al secondo (10 Hz)",
        "L'algoritmo di Antares Auto-Tune fu inventato nel 1501 a Venezia da Ottaviano Petrucci per intonare i liuti",
        "Aumentare la risoluzione da 4-bit a 24-bit aumenta enormemente il rumore di fondo e peggiora la dinamica",
        "Lo standard VST del 1996 impedisce a un computer di generare qualsiasi suono senza un nastro magnetico da 2 pollici collegato"
    ], 4, "Nessuna delle quattro risposte precedenti è corretta: per registrare fino a 20 kHz servono oltre 40.000 campioni/s (es. 44,1 kHz), Auto-Tune è del 1997 (Andy Hildebrand), i 24-bit offrono ~144 dB di dinamica pulita e il VST esegue strumenti ed effetti direttamente nella CPU.")
]

# Verify exact counts: 8 chapters * 15 questions = 120 questions
by_chap = {}
for q in QUESTIONS:
    by_chap.setdefault(q[0], []).append(q)

print("TOTAL QUESTIONS:", len(QUESTIONS))
for ch, items in sorted(by_chap.items()):
    none_correct = sum(1 for x in items if x[4] == 4)
    print(f"  Chapter {ch}: {len(items)} questions (including {none_correct} where 'Nessuna delle risposte precedenti' is the correct answer)")

db_out = {
    "course": "Laboratorio di Innovazione e Tecnologia Musicale (LITM) — Tecnologia e Creatività",
    "total_questions": len(QUESTIONS),
    "questions_per_chapter": 15,
    "exam_draw_per_chapter": 2,
    "exam_total_questions": 16,
    "score_min": 0,
    "score_max": 100,
    "questions": [
        {
            "chapter": q[0],
            "id": q[1],
            "question": q[2],
            "options": q[3] + ["Nessuna delle risposte precedenti"],
            "correct": q[4],
            "explanation": q[5]
        }
        for q in QUESTIONS
    ]
}

(BASE / "databases" / "exam_questions.json").write_text(json.dumps(db_out, indent=2, ensure_ascii=False), encoding="utf-8")
print("Saved databases/exam_questions.json!")
