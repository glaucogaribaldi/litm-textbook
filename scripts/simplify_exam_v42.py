import json
import re
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
WEB_BOOK = BASE / "web_book"
DOCS = WEB_BOOK / "src" / "content" / "docs"
PUBLIC_SIMS = WEB_BOOK / "public" / "simulators"
ROOT_SIMS = BASE / "simulators"

# 120 SEMPLICI, CHIARE E DIRETTE DOMANDE D'ESAME (15 PER CAPITOLO)
# Formato: (capitolo, id, domanda, [A, B, C, D], indice_corretto_0_a_4, spiegazione_breve)
# L'opzione 5 (indice 4) "Nessuna delle risposte precedenti" viene aggiunta automaticamente.
QUESTIONS = [
    # ==================== CAPITOLO 01 — LE ORIGINI (15) ====================
    ("01", "q01_01", "Quali sono tra i più antichi strumenti musicali mai ritrovati dall'archeologia?", [
        "Flauti preistorici scavati in osso e avorio",
        "Chitarre elettriche in bronzo",
        "Pianoforti a coda in legno d'abete",
        "Trombe in ottone con pistoni"
    ], 0, "Nelle grotte preistoriche sono stati ritrovati flauti in osso e avorio risalenti a circa 40.000 anni fa."),

    ("01", "q01_02", "Che cosa studia l'archeoacustica?", [
        "Le proprietà sonore e l'acustica di grotte e siti antichi",
        "La riparazione degli amplificatori a valvole moderni",
        "La vendita di dischi in vinile nei mercatini",
        "La programmazione dei sintetizzatori digitali"
    ], 0, "L'archeoacustica analizza come risuonavano le caverne e gli spazi usati dall'uomo antico."),

    ("01", "q01_03", "Con quale semplice strumento a una sola corda Pitagora studiò i rapporti tra le note?", [
        "Il monocordo",
        "Il sassofono",
        "Il pianoforte",
        "La batteria"
    ], 0, "Pitagora usò il monocordo per scoprire che dividendo una corda in rapporti semplici si ottengono consonanze musicali."),

    ("01", "q01_04", "Che cosa permette all'orecchio di distinguere un violino da un flauto che suonano la stessa nota?", [
        "Il timbro",
        "La velocità del brano",
        "La lunghezza della sala",
        "Il numero di pagine dello spartito"
    ], 0, "Il timbro è il 'colore' del suono, legato agli armonici prodotti dallo strumento."),

    ("01", "q01_05", "Che cosa succede se si divide esattamente a metà una corda che vibra?", [
        "La nota sale di un'ottava",
        "La corda non produce più alcun suono",
        "La nota scende di due ottave",
        "Il suono diventa un rumore bianco"
    ], 0, "Dimezzando la lunghezza della corda la frequenza raddoppia e si sente l'ottava superiore."),

    ("01", "q01_06", "Chi ha inventato il pianoforte (il 'gravecembalo col piano e forte') a Firenze intorno al 1700?", [
        "Bartolomeo Cristofori",
        "Thomas Edison",
        "Robert Moog",
        "Guido d'Arezzo"
    ], 0, "Bartolomeo Cristofori progettò la meccanica a martelletti che permise di suonare sia piano che forte."),

    ("01", "q01_07", "Qual è la grande novità del pianoforte rispetto al clavicembalo?", [
        "Permette di variare il volume del suono in base alla forza con cui si preme il tasto",
        "Funziona solo collegato alla corrente elettrica",
        "Non possiede corde ma solo canne d'organo",
        "Può suonare una sola nota alla volta"
    ], 0, "Nel clavicembalo le corde sono pizzicate sempre con la stessa forza; nel pianoforte i martelletti rispondono al tocco."),

    ("01", "q01_08", "Quale vantaggio offre il temperamento equabile?", [
        "Divide l'ottava in 12 semitoni uguali e permette di suonare in tutte le tonalità",
        "Elimina tutti i tasti neri dalla tastiera",
        "Permette di registrare la voce su disco",
        "Rende inutile accordare gli strumenti"
    ], 0, "Il temperamento equabile rende tutte le 12 tonalità utilizzabili senza stonature fastidiose."),

    ("01", "q01_09", "Quale celebre raccolta di Johann Sebastian Bach (1722) esplora tutte le tonalità maggiori e minori?", [
        "Il clavicembalo ben temperato",
        "La Nona Sinfonia",
        "Thriller",
        "4'33\""
    ], 0, "Bach scrisse Preludi e Fughe in tutte le tonalità per dimostrare le possibilità della nuova accordatura."),

    ("01", "q01_10", "Quale famoso compositore sfruttò al massimo la potenza e i contrasti del nuovo pianoforte nelle sue Sonate?", [
        "Ludwig van Beethoven",
        "Enrico Caruso",
        "DJ Kool Herc",
        "Giorgio Moroder"
    ], 0, "Beethoven spinse il pianoforte verso forti contrasti tra pianissimo e fortissimo, come nella Sonata 'Chiaro di luna'."),

    ("01", "q01_11", "In che modo una grande cattedrale con molto riverbero influenza la musica che vi si esegue?", [
        "Favorisce canti lenti e note lunghe, perché i suoni veloci si impasterebbero",
        "Favorisce solo la musica rap ad altissima velocità",
        "Cancella completamente la voce dei cantanti",
        "Non ha alcun effetto sul suono"
    ], 0, "L'acustica dello spazio funziona come una cassa armonica: un riverbero lungo invita a tempi più distesi."),

    ("01", "q01_12", "Che cosa accade durante l'esecuzione del brano 4'33\" (1952) di John Cage?", [
        "Il pianista resta in silenzio per mostrare che i suoni dell'ambiente sono già musica",
        "Il pianista suona 433 note al minuto senza fermarsi",
        "Viene riprodotto un disco dei Beatles al contrario",
        "Un computer compone automaticamente una sinfonia"
    ], 0, "In 4'33\" il silenzio dell'esecutore porta il pubblico ad ascoltare i suoni reali della sala."),

    ("01", "q01_13", "Che cosa sono i 'battimenti acustici'?", [
        "Pulsazioni di volume che si sentono quando due note molto vicine suonano insieme",
        "I colpi di batteria campionati nell'hip-hop",
        "Il rumore dei piedi sul palco",
        "Un difetto esclusivo degli smartphone"
    ], 0, "Due frequenze molto vicine (es. 440 Hz e 442 Hz) interferiscono creando una pulsazione regolare del volume."),

    ("01", "q01_14", "Qual è il filo conduttore del corso LITM sul rapporto tra tecnologia e creatività?", [
        "Ogni nuova tecnologia cambia i limiti e apre nuove possibilità espressive ai musicisti",
        "La tecnologia musicale è nata solo dopo l'invenzione di Internet",
        "Gli strumenti antichi non sono forme di tecnologia",
        "La creatività scompare appena si usa una macchina"
    ], 0, "Dai flauti in osso alle DAW, ogni innovazione tecnica trasforma il modo di pensare e creare musica."),

    ("01", "q01_15", "Quale tra queste affermazioni sul pianoforte di Bartolomeo Cristofori è corretta?", [
        "Fu inventato a New York nel 1983",
        "Funzionava con il protocollo digitale MIDI",
        "Registrava la voce su nastro magnetico",
        "Non aveva tasti né corde"
    ], 4, "Nessuna delle quattro opzioni è corretta: Cristofori inventò il pianoforte a Firenze intorno al 1700 con corde percosse da martelletti."),

    # ==================== CAPITOLO 02 — NOTAZIONE E STAMPA (15) ====================
    ("02", "q02_01", "Come veniva tramandata la musica prima dell'invenzione della scrittura musicale?", [
        "A memoria e per tradizione orale, di generazione in generazione",
        "Tramite file audio digitali",
        "Attraverso dischi in vinile",
        "Con la radio satellitare"
    ], 0, "Prima della notazione, la memoria dei cantori e dei musicisti era l'unico archivio possibile."),

    ("02", "q02_02", "A che cosa servivano i primi 'neumi' nei manoscritti medievali?", [
        "A ricordare l'andamento della melodia (se la voce saliva o scendeva) a chi conosceva già il canto",
        "A indicare il volume in decibel",
        "A collegare i microfoni al mixer",
        "A stampare le copertine dei dischi"
    ], 0, "I primi neumi senza rigo erano un promemoria grafico del movimento melodico."),

    ("02", "q02_03", "Che cosa indicava la 'chironomia' nel canto antico?", [
        "I gesti delle mani del maestro per guidare l'andamento della melodia del coro",
        "Un tipo di chitarra rinascimentale",
        "La velocità di rotazione di un disco",
        "La costruzione delle campane"
    ], 0, "Il direttore disegnava nell'aria con la mano il salire e scendere della melodia."),

    ("02", "q02_04", "Chi ha introdotto il rigo musicale e i nomi delle note (Ut, Re, Mi, Fa, Sol, La) intorno all'anno 1025?", [
        "Guido d'Arezzo",
        "Antonio Stradivari",
        "Thomas Edison",
        "Bob Moog"
    ], 0, "Il monaco Guido d'Arezzo inventò il rigo a quattro linee (tetragramma) e il sistema delle sillabe musicali."),

    ("02", "q02_05", "A che cosa serviva la 'Mano Guidoniana'?", [
        "Come mappa visiva sulle dita per imparare e ricordare le note a memoria",
        "Per suonare il tamburo senza bacchette",
        "Per tagliare il nastro magnetico",
        "Per misurare il tempo in secondi"
    ], 0, "Ogni falange della mano corrispondeva a una nota, aiutando gli allievi a intonare i canti."),

    ("02", "q02_06", "Quale problema risolse l'introduzione del rigo musicale (tetragramma e poi pentagramma)?", [
        "Permise di leggere con precisione l'altezza delle note anche senza aver mai sentito prima il brano",
        "Permise di registrare la voce reale del cantante",
        "Rese inutile la presenza dei musicisti",
        "Eliminò il ritmo dalla musica"
    ], 0, "Con il rigo le note hanno una posizione visiva esatta e un brano può essere letto a prima vista."),

    ("02", "q02_07", "Perché fu necessario inventare la notazione ritmica (mensurale) quando nacque la polifonia?", [
        "Per far andare a tempo più voci diverse che cantavano insieme",
        "Per risparmiare carta nei monasteri",
        "Per aumentare il volume delle campane",
        "Per impedire ai cantori di respirare"
    ], 0, "Quando più melodie si intrecciano, occorre sapere esattamente quanto dura ogni singola nota."),

    ("02", "q02_08", "Quale celebre compositore della cattedrale di Notre-Dame a Parigi scrisse grandi polifonie come Viderunt omnes?", [
        "Pérotin",
        "Elvis Presley",
        "Miles Davis",
        "Giorgio Moroder"
    ], 0, "Pérotin sviluppò a Parigi la polifonia a tre e quattro voci intorno al 1200."),

    ("02", "q02_09", "Quale grande innovazione portò Ottaviano Petrucci a Venezia nel 1501?", [
        "La prima stampa musicale a caratteri mobili (Odhecaton)",
        "Il primo grammofono a disco",
        "Il primo sintetizzatore portatile",
        "Il primo microfono a condensatore"
    ], 0, "Con Petrucci le partiture poterono essere stampate in molte copie e diffuse in tutta Europa."),

    ("02", "q02_10", "Come cambiò il ruolo del compositore dopo l'arrivo della stampa musicale?", [
        "Le sue opere diventarono famose ovunque con il suo nome stampato sopra",
        "I compositori smisero di scrivere musica",
        "Nessuno poté più comprare gli spartiti",
        "La musica diventò solo improvvisata"
    ], 0, "La stampa creò un mercato editoriale e rese celebre la figura dell'autore, come Josquin des Prez."),

    ("02", "q02_11", "In una partitura tradizionale su pentagramma, che cosa indicano l'asse verticale e l'asse orizzontale?", [
        "Verticale = altezza delle note; Orizzontale = scorrere del tempo",
        "Verticale = volume; Orizzontale = nome dello strumento",
        "Verticale = anno di nascita; Orizzontale = numero di musicisti",
        "Verticale = durata; Orizzontale = costo dello spartito"
    ], 0, "Il pentagramma è un grafico del suono: più in alto la nota è acuta, da sinistra a destra scorre il tempo."),

    ("02", "q02_12", "Che cosa NON riesce a fissare completamente una partitura scritta, lasciandolo all'interprete?", [
        "Le sfumature del timbro personale, del gesto e dell'espressività dal vivo",
        "Il nome delle note",
        "Il numero delle voci",
        "La tonalità del brano"
    ], 0, "Per questo due musicisti che leggono lo stesso spartito producono sempre esecuzioni diverse."),

    ("02", "q02_13", "Che cos'è una 'partitura grafica' del Novecento, come Treatise di Cornelius Cardew?", [
        "Una partitura fatta di linee, cerchi e disegni liberi che l'esecutore interpreta in modo creativo",
        "Uno spartito stampato solo in bianco e nero senza errori",
        "Un file MP3 salvato su chiavetta USB",
        "Un disegno della tastiera del pianoforte"
    ], 0, "Le partiture grafiche superano il pentagramma classico affidandosi a segni visivi aperti all'interpretazione."),

    ("02", "q02_14", "Quale celebre compositore rinascimentale divenne una 'star' europea grazie alla stampa delle sue opere, come Mille regretz?", [
        "Josquin des Prez",
        "John Cage",
        "J Dilla",
        "Les Paul"
    ], 0, "Josquin des Prez fu uno dei primi autori la cui musica si diffuse su larga scala grazie alla stampa."),

    ("02", "q02_15", "Quale tra queste affermazioni sulla notazione musicale è corretta?", [
        "La stampa di Petrucci del 1501 registrava direttamente la voce reale dei cantanti su vinile",
        "Guido d'Arezzo inventò il pentagramma usando un computer portatile",
        "I neumi medievali erano file digitali scaricabili da Spotify",
        "La scrittura musicale ha reso del tutto inutile il ruolo dell'interprete"
    ], 4, "Nessuna delle quattro opzioni è corretta: la notazione fissa le istruzioni scritte, non il suono registrato, e richiede sempre un interprete."),

    # ==================== CAPITOLO 03 — LA REGISTRAZIONE SONORA (15) ====================
    ("03", "q03_01", "Che cosa faceva il Fonautografo di Scott de Martinville (1857)?", [
        "Disegnava visivamente le onde della voce su carta annerita, ma non poteva riascoltarle",
        "Riproduceva dischi in vinile in stereo",
        "Trasmetteva musica via radio",
        "Correggeva l'intonazione dei cantanti"
    ], 0, "Il Fonautografo tracciava la voce per studiarla con gli occhi; la sua registrazione del 1860 è stata riascoltata solo nel 2008."),

    ("03", "q03_02", "Chi ha inventato il Fonografo nel 1877, la prima macchina capace sia di registrare che di riascoltare il suono?", [
        "Thomas Edison",
        "Guido d'Arezzo",
        "Johann Sebastian Bach",
        "Bob Moog"
    ], 0, "Thomas Edison incise e riascoltò per la prima volta la voce umana su un cilindro rivestito di stagnola."),

    ("03", "q03_03", "Quale supporto usava il Fonografo di Edison rispetto al Grammofono di Berliner?", [
        "Edison usava il cilindro; Berliner introdusse il disco piatto",
        "Edison usava il CD; Berliner usava la chiavetta USB",
        "Edison usava il nastro; Berliner usava il pentagramma",
        "Entrambi usavano file digitali"
    ], 0, "Il cilindro di Edison venne poi superato dal disco piatto di Emile Berliner (1887)."),

    ("03", "q03_04", "Perché il disco piatto di Emile Berliner vinse la sfida commerciale contro il cilindro di Edison?", [
        "Perché i dischi piatti si potevano stampare facilmente in migliaia di copie identiche",
        "Perché i dischi piatti duravano 5 ore per lato",
        "Perché il disco piatto funzionava senza puntina",
        "Perché il cilindro non poteva registrare la voce"
    ], 0, "Da una matrice metallica si potevano stampare moltissimi dischi in serie, facendo nascere l'industria discografica."),

    ("03", "q03_05", "Come veniva registrato il suono prima del 1925 (era della registrazione acustica)?", [
        "Senza microfoni né elettricità: i musicisti suonavano direttamente davanti a una grande tromba meccanica",
        "Con microfoni wireless e computer portatili",
        "Su registratori multitraccia a 24 piste",
        "Tramite plug-in digitali"
    ], 0, "L'energia stessa della voce e degli strumenti davanti all'imbuto faceva muovere meccanicamente lo stilo incisore."),

    ("03", "q03_06", "Che cos'era il 'Violino Stroh' usato nelle prime sale d'incisione?", [
        "Un violino con una tromba metallica al posto della cassa di legno per dirigere il suono nell'imbuto",
        "Un violino elettrico collegato al Wi-Fi",
        "Un violino minuscolo per bambini",
        "Un software per computer"
    ], 0, "Il violino tradizionale era troppo debole per la tromba meccanica: la campana in ottone del Violino Stroh risolveva il problema."),

    ("03", "q03_07", "Quale celebre tenore italiano diventò il primo grande divo dell'industria discografica nel 1902?", [
        "Enrico Caruso",
        "Elvis Presley",
        "Michael Jackson",
        "Miles Davis"
    ], 0, "La voce potente di Enrico Caruso si incideva benissimo sulla tromba acustica, vendendo dischi in tutto il mondo."),

    ("03", "q03_08", "Quale caratteristica del disco a 78 giri ha portato alla nascita della classica 'canzone di 3 minuti'?", [
        "Una facciata del disco da 10 pollici poteva contenere al massimo circa 3 minuti di musica",
        "Una legge statale vietava canzoni più lunghe",
        "I cantanti si stancavano dopo 3 minuti",
        "La puntina si scioglieva dopo 3 minuti"
    ], 0, "Il limite fisico del supporto (circa 3 minuti per lato) divenne la durata standard della canzone pop e jazz."),

    ("03", "q03_09", "Che cosa cambiò nel 1925 con l'arrivo della registrazione elettrica?", [
        "Arrivarono il microfono e l'amplificatore, catturando finalmente anche i bassi, gli acuti e le voci morbide",
        "Si smise completamente di registrare dischi",
        "Si tornò ai cilindri di stagnola",
        "I musicisti dovettero urlare ancora più forte"
    ], 0, "Il microfono elettrico sostituì la tromba meccanica migliorando enormemente qualità, dinamica e realismo."),

    ("03", "q03_10", "Quale nuovo stile di canto nacque dopo il 1925 grazie al microfono elettrico?", [
        "Il crooning: un canto intimo, morbido e vicino al microfono",
        "Il canto urlato senza microfono",
        "Il canto gregoriano medievale",
        "Il canto solo strumentale"
    ], 0, "Con il microfono non serviva più proiettare la voce a pieni polmoni: si poteva cantare in modo confidenziale e sussurrato."),

    ("03", "q03_11", "Come veniva deciso il volume dei vari strumenti in una sala d'incisione prima del 1925?", [
        "Spostando fisicamente i musicisti più vicini o più lontani dalla tromba",
        "Muovendo i fader del mixer digitale",
        "Usando un compressore software",
        "Alzando il volume dal telecomando"
    ], 0, "Non esistendo mixer né microfoni, il bilanciamento si faceva disponendo i musicisti nello spazio."),

    ("03", "q03_12", "Quale grande musicista jazz mostrò la nitidezza della nuova registrazione elettrica nel 1928 con West End Blues?", [
        "Louis Armstrong",
        "Antonio Vivaldi",
        "Billie Eilish",
        "DJ Premier"
    ], 0, "In West End Blues (1928) la tromba e la voce di Louis Armstrong suonano brillanti e naturali grazie al microfono elettrico."),

    ("03", "q03_13", "Perché prima del 1925 il contrabbasso veniva spesso sostituito dalla tuba nelle registrazioni jazz?", [
        "Perché la tuba aveva un suono più diretto che entrava meglio nella tromba meccanica",
        "Perché il contrabbasso non era ancora stato inventato",
        "Perché la tuba era silenziosa",
        "Perché il contrabbasso era vietato nei teatri"
    ], 0, "La tromba acustica faticava a raccogliere le note gravi del contrabbasso pizzicato, mentre la tuba era ben udibile."),

    ("03", "q03_14", "Quale grande cambiamento culturale portò la registrazione sonora nella vita delle persone?", [
        "Per la prima volta la musica si poteva riascoltare a casa quando si voleva, senza avere musicisti dal vivo",
        "Le persone smisero completamente di andare ai concerti per sempre",
        "La musica diventò ascoltabile solo nelle chiese",
        "Tutti gli strumenti acustici furono distrutti"
    ], 0, "La registrazione rese la musica trasportabile, ripetibile e accessibile nella vita quotidiana."),

    ("03", "q03_15", "Quale tra queste affermazioni sui dischi a 78 giri degli inizi del Novecento è corretta?", [
        "Permettevano di correggere una singola nota sbagliata con il mouse",
        "Erano letti da un raggio laser blu",
        "Contenevano fino a 12 ore di musica per facciata",
        "Si collegavano via Bluetooth agli auricolari"
    ], 4, "Nessuna delle quattro opzioni è corretta: i 78 giri erano dischi meccanici in gommalacca della durata di circa 3 minuti per facciata."),

    # ==================== CAPITOLO 04 — NASTRO MAGNETICO E STUDIO (15) ====================
    ("04", "q04_01", "Quale grande possibilità creativa introdusse il nastro magnetico rispetto all'incisione diretta su disco?", [
        "Si poteva tagliare, incollare, correggere e montare il suono come una pellicola cinematografica",
        "Non si poteva più riascoltare ciò che si era registrato",
        "I brani dovevano durare meno di 10 secondi",
        "Si poteva registrare solo la voce parlata"
    ], 0, "Con la lametta e il nastro adesivo si potevano unire le parti migliori di diverse registrazioni."),

    ("04", "q04_02", "Dove nacque negli anni Trenta il primo registratore a nastro magnetico moderno (Magnetophon)?", [
        "In Germania",
        "In Giamaica",
        "In Australia",
        "In Brasile"
    ], 0, "Sviluppato in Germania (AEG/BASF), il Magnetophon fu poi portato negli Stati Uniti dopo il 1945 e ispirò l'Ampex."),

    ("04", "q04_03", "Quale compositore francese lanciò nel 1948 la 'Musique Concrète', creando musica da suoni reali registrati?", [
        "Pierre Schaeffer",
        "Giuseppe Verdi",
        "Enrico Caruso",
        "Bartolomeo Cristofori"
    ], 0, "Pierre Schaeffer a Parigi registrava treni, voci e oggetti per trasformarli e montarli come nuova musica."),

    ("04", "q04_04", "Quale celebre centro di musica elettronica e su nastro fu fondato a Milano nel 1955 da Luciano Berio e Bruno Maderna?", [
        "Lo Studio di Fonologia della RAI di Milano",
        "Il Sun Studio di Memphis",
        "Gli Abbey Road Studios",
        "La Scala di Venezia"
    ], 0, "Lo Studio di Fonologia della RAI di Milano fu uno dei centri più importanti al mondo per la sperimentazione su nastro."),

    ("04", "q04_05", "Quale famoso produttore del Sun Studio di Memphis creò il tipico eco breve ('slapback echo') sulla voce di Elvis Presley?", [
        "Sam Phillips",
        "George Martin",
        "Quincy Jones",
        "Giorgio Moroder"
    ], 0, "Sam Phillips ottenne lo slapback echo sfruttando il breve ritardo tra due testine del registratore a nastro."),

    ("04", "q04_06", "In che cosa consiste l'overdub (sovraincisione)?", [
        "Registrare nuove parti musicali una sopra l'altra ascoltando ciò che è già stato inciso",
        "Cancellare completamente un nastro magnetico",
        "Suonare un brano solo una volta dal vivo senza microfoni",
        "Abbassare la luminosità dello studio"
    ], 0, "La sovraincisione permette di costruire un brano a strati, aggiungendo strumenti e voci in momenti diversi."),

    ("04", "q04_07", "Quale chitarrista e inventore fu il pioniere della sovraincisione e del registratore multitraccia con Ampex?", [
        "Les Paul",
        "Ludwig van Beethoven",
        "Louis Armstrong",
        "Enrico Caruso"
    ], 0, "Les Paul (insieme a Mary Ford in How High the Moon) dimostrò come stratificare decine di chitarre e voci su nastro."),

    ("04", "q04_08", "Quale celebre microfono a condensatore valvolare del 1949 diventò lo standard per le grandi voci in studio?", [
        "Neumann U 47",
        "Violino Stroh",
        "Theremin",
        "Akai MPC60"
    ], 0, "Il Neumann U 47 è stato il microfono di riferimento per artisti come Frank Sinatra e i Beatles."),

    ("04", "q04_09", "Su quante piste registravano i Beatles i loro grandi capolavori di studio come Revolver e Sgt. Pepper's (1966–1967)?", [
        "Su 4 piste (registratore Studer J37)",
        "Su 128 piste digitali",
        "Su un cilindro di cera",
        "Su una sola cassetta portatile"
    ], 0, "Ad Abbey Road lavoravano su 4 piste, riversandole su un secondo registratore per liberare spazio a nuovi strati."),

    ("04", "q04_10", "Chi era lo storico produttore dei Beatles agli Abbey Road Studios?", [
        "George Martin",
        "Sam Phillips",
        "Roger Linn",
        "Andy Hildebrand"
    ], 0, "George Martin (con il fonico Geoff Emerick) trasformò lo studio di Abbey Road nel quinto strumento dei Beatles."),

    ("04", "q04_11", "Che cosa sono i 'tape loops' usati dai Beatles in Tomorrow Never Knows (1966)?", [
        "Anelli chiusi di nastro magnetico che ripetono all'infinito un frammento sonoro",
        "Cuffie senza fili per il pubblico",
        "Microfoni fissati sulla batteria",
        "Cavi elettrici colorati"
    ], 0, "I Beatles crearono anelli di nastro riprodotti in loop contemporaneamente su più registratori e dosati al mixer."),

    ("04", "q04_12", "Come fu assemblato il brano Strawberry Fields Forever (1967) dei Beatles?", [
        "Unendo due versioni registrate in velocità e tonalità diverse, portate a combaciare cambiando la velocità del nastro",
        "Registrandolo dal vivo in un solo minuto senza tagli",
        "Usando solo una chitarra acustica",
        "Scaricando basi pronte da Internet"
    ], 0, "Variando la velocità dei registratori (varispeed), George Martin riuscì a giuntare con la lametta due versioni molto diverse."),

    ("04", "q04_13", "Che cosa significa 'varispeed' nella registrazione su nastro magnetico?", [
        "Accelerare o rallentare la velocità di scorrimento del nastro per cambiare intonazione e timbro",
        "Scegliere il colore della copertina dell'album",
        "Accendere e spegnere le luci della sala",
        "Cambiare le corde della chitarra"
    ], 0, "Rallentando o accelerando il nastro (come in Rain dei Beatles) si ottengono colori timbrici impossibili dal vivo."),

    ("04", "q04_14", "Quale idea fondamentale emerge negli anni Sessanta con lo studio di registrazione?", [
        "Lo studio non fotografa più solo un concerto, ma diventa esso stesso uno strumento per comporre",
        "Lo studio serve solo a registrare conferenze parlate",
        "Non si possono più usare strumenti acustici in studio",
        "I dischi smettono di essere prodotti"
    ], 0, "Produttori e musicisti iniziano a creare in studio opere che non potrebbero essere riprodotte identiche dal vivo."),

    ("04", "q04_15", "Quale tra queste affermazioni sul nastro magnetico è corretta?", [
        "Non poteva mai essere tagliato né giuntato",
        "Fu inventato nel 2005 insieme agli smartphone",
        "Funzionava solo con il protocollo MIDI",
        "Permetteva di salvare solo testi scritti e non suoni"
    ], 4, "Nessuna delle quattro opzioni è corretta: il nastro magnetico si diffuse dagli anni '30–'40 proprio grazie alla qualità sonora e alla possibilità di montaggio."),

    # ==================== CAPITOLO 05 — STUDIO, SEGNALE E MIX (15) ====================
    ("05", "q05_01", "Che cosa si intende per 'Signal Flow' (flusso del segnale) in studio?", [
        "Il percorso ordinato che fa il suono dal microfono fino agli altoparlanti",
        "Il numero di biglietti venduti per un concerto",
        "La velocità della connessione Internet dello studio",
        "La lunghezza dei testi di una canzone"
    ], 0, "Capire il Signal Flow significa sapere in ogni momento da dove arriva il suono e quali dispositivi attraversa."),

    ("05", "q05_02", "Qual è la differenza pratica tra 'Gain' e 'Fader' su un mixer?", [
        "Il Gain regola il livello del segnale in ingresso dal microfono; il Fader regola il volume finale della traccia nel mix",
        "Il Gain serve solo per le chitarre e il Fader solo per le voci",
        "Sono esattamente la stessa manopola con due nomi diversi",
        "Il Fader serve a spegnere i microfoni"
    ], 0, "Prima si imposta bene il Gain in ingresso per avere un segnale pulito, poi si bilanciano i volumi con i Fader."),

    ("05", "q05_03", "Quale tipo di microfono richiede di solito l'alimentazione Phantom (+48V) per funzionare?", [
        "Il microfono a condensatore",
        "Il megafono di plastica",
        "Il flauto traverso",
        "La tromba del grammofono"
    ], 0, "I microfoni a condensatore da studio (come il Neumann U87) hanno bisogno della Phantom +48V per alimentare la capsula."),

    ("05", "q05_04", "Quale tipo di microfono è più robusto e più usato dal vivo sui palchi per la voce (es. Shure SM58)?", [
        "Il microfono dinamico",
        "Il microfono a cilindro di cera",
        "Il fonautografo",
        "Il sintetizzatore modulare"
    ], 0, "Il microfono dinamico non richiede Phantom, resiste a volumi altissimi e agli urti sul palco."),

    ("05", "q05_05", "Che cosa descrive il 'diagramma polare' di un microfono?", [
        "Da quali direzioni il microfono capta meglio il suono e da quali lo attenua",
        "La temperatura della sala di registrazione",
        "Il prezzo del microfono nei negozi",
        "Il colore della griglia protettiva"
    ], 0, "Un microfono omnidirezionale capta tutto a 360°, mentre un cardioide si concentra sul suono frontale."),

    ("05", "q05_06", "Che cosa succede alla voce quando ci si avvicina molto a un microfono direzionale (effetto di prossimità)?", [
        "Le frequenze basse aumentano e la voce diventa più calda e profonda",
        "La voce diventa acutissima e metallica",
        "Il microfono smette di registrare",
        "La voce viene tradotta in un'altra lingua"
    ], 0, "L'effetto di prossimità rinforza i toni gravi quando il cantante si avvicina molto alla capsula."),

    ("05", "q05_07", "A che cosa serve il 'Panning' (Pan-Pot) nel mixaggio stereo?", [
        "A collocare uno strumento nello spazio tra cassa sinistra, centro e cassa destra",
        "A rendere una canzone più veloce o più lenta",
        "A correggere le note stonate",
        "A cancellare il testo della canzone"
    ], 0, "Il Panning costruisce la larghezza del palco stereofonico posizionando gli strumenti tra sinistra e destra."),

    ("05", "q05_08", "Come si crea il 'centro fantasma' nell'ascolto su due casse stereo (sinistra e destra)?", [
        "Inviando lo stesso suono con uguale volume a entrambe le casse, così sembra provenire dal centro",
        "Usando obbligatoriamente dieci casse acustiche",
        "Spegnendo la cassa destra",
        "Ascoltando solo con un orecchio"
    ], 0, "Quando sinistra e destra emettono il segnale identico, il cervello localizza la voce o la cassa esattamente al centro."),

    ("05", "q05_09", "A che cosa serve l'Equalizzatore (EQ) nel mixaggio?", [
        "A bilanciare le frequenze (bassi, medi e acuti) per dare chiarezza e spazio a ogni strumento",
        "A cambiare la durata del brano",
        "A collegare il cavo MIDI",
        "A stampare la partitura su carta"
    ], 0, "L'equalizzatore modella il timbro, tagliando le frequenze che disturbano o valorizzando quelle utili."),

    ("05", "q05_10", "Qual è la funzione principale del Compressore audio?", [
        "Ridurre la differenza tra i suoni più forti e quelli più deboli per rendere una traccia più stabile e presente",
        "Trasformare un file audio in un'immagine",
        "Rimuovere tutti gli strumenti tranne il pianoforte",
        "Spostare il suono da sinistra a destra"
    ], 0, "Il compressore controlla la dinamica, rendendo la voce o la batteria più compatte e omogenee nel mix."),

    ("05", "q05_11", "A che cosa serve il Riverbero nel mixaggio?", [
        "A creare un senso di spazio e profondità, come se lo strumento suonasse in una stanza o in una sala",
        "A togliere tutte le note basse",
        "A fermare il brano a metà",
        "A cambiare l'accordatura degli strumenti"
    ], 0, "Il riverbero simula le riflessioni dell'ambiente, collocando gli strumenti più vicini o più lontani."),

    ("05", "q05_12", "Quale celebre album jazz del 1959 di Miles Davis è un modello di ripresa stereo naturale e spazio realistico?", [
        "Kind of Blue",
        "Donuts",
        "Believe",
        "Switched-On Bach"
    ], 0, "Kind of Blue (1959) cattura l'acustica autentica della sala facendo percepire i musicisti come su un palco reale."),

    ("05", "q05_13", "Quale famosissimo brano di Phil Collins (1981) rese celebre il suono esplosivo della batteria con 'gated reverb'?", [
        "In the Air Tonight",
        "Vesti la giubba",
        "4'33\"",
        "Mille regretz"
    ], 0, "In In the Air Tonight il riverbero compresso della batteria viene tagliato di netto da un gate, diventando il simbolo degli anni '80."),

    ("05", "q05_14", "Quale famoso album di Michael Jackson (1982), mixato da Bruce Swedien, è un riferimento per pulizia e groove in studio?", [
        "Thriller (con brani come Billie Jean)",
        "Revolver",
        "Treatise",
        "The Grey Album"
    ], 0, "Bruce Swedien e Quincy Jones scolpirono in Billie Jean una batteria asciuttissima e un mix leggendario."),

    ("05", "q05_15", "Quale tra queste affermazioni sul mixaggio in studio è corretta?", [
        "L'equalizzatore serve esclusivamente a cambiare i BPM della batteria",
        "Il compressore serve a spostare un suono da sinistra a destra",
        "Il riverbero serve a cambiare il testo cantato",
        "Il Panning serve a correggere l'intonazione di una nota"
    ], 4, "Nessuna delle quattro opzioni è corretta: EQ gestisce le frequenze, Compressore la dinamica, Riverbero lo spazio e Panning sinistra/destra."),

    # ==================== CAPITOLO 06 — SINTETIZZATORI E MIDI (15) ====================
    ("06", "q06_01", "Quale strumento elettronico del 1920 si suona muovendo le mani nell'aria senza mai toccarlo?", [
        "Il Theremin",
        "Il pianoforte",
        "Il Mellotron",
        "La batteria acustica"
    ], 0, "Nel Theremin due antenne rilevano la distanza delle mani: una controlla l'altezza della nota e l'altra il volume."),

    ("06", "q06_02", "Come produceva i suoni di flauti e archi il Mellotron (usato dai Beatles in Strawberry Fields Forever)?", [
        "Ogni tasto faceva scorrere una vera striscia di nastro magnetico registrata in precedenza",
        "Usava un computer collegato a Internet",
        "Soffiava aria in veri flauti di legno nascosti dentro",
        "Percuoteva corde di acciaio con martelletti"
    ], 0, "Il Mellotron era un antenato elettromeccanico del campionatore basato su strisce di nastro sotto ogni tasto."),

    ("06", "q06_03", "Chi ha progettato i celebri sintetizzatori analogici dotati di tastiera tradizionale, culminati nel Minimoog (1970)?", [
        "Robert Moog",
        "Thomas Edison",
        "Ottaviano Petrucci",
        "Enrico Caruso"
    ], 0, "Bob Moog portò il sintetizzatore nelle band pop, rock e jazz grazie alla tastiera familiare e al Minimoog portatile."),

    ("06", "q06_04", "In che cosa la visione di Don Buchla (West Coast) si differenziava da quella di Bob Moog (East Coast)?", [
        "Buchla rifiutò la tastiera da pianoforte preferendo superfici tattili e un approccio più sperimentale",
        "Buchla costruiva solo violini classici in legno",
        "Buchla inventò il grammofono a manovella",
        "Non c'era alcuna differenza tra i due"
    ], 0, "Moog dialogava con i tastieristi tradizionali, mentre Buchla cercava nuove interfacce non legate al pianoforte."),

    ("06", "q06_05", "Come funziona in modo semplice la 'sintesi sottrattiva' tipica del Minimoog?", [
        "Si parte da un suono elettrico ricco di armonici (oscillatore) e lo si scolpisce togliendo frequenze con un filtro",
        "Si registra una canzone dalla radio e la si rallenta",
        "Si sommano solo colpi di batteria acustica",
        "Si scrive uno spartito su pergamena"
    ], 0, "Come uno scultore che toglie materia dal marmo, il filtro taglia le frequenze in eccesso modellando il timbro."),

    ("06", "q06_06", "Che cosa fa la manopola 'Cutoff' del filtro passa-basso di un sintetizzatore?", [
        "Chiudendola toglie gli acuti rendendo il suono scuro e morbido; aprendola lo rende brillante",
        "Spegne il computer",
        "Cambia il numero di tracce del brano",
        "Regola il tempo del metronomo"
    ], 0, "Il Cutoff fissa il punto oltre il quale le frequenze acute vengono attenuate dal filtro."),

    ("06", "q06_07", "A che cosa serve l'inviluppo ADSR (Attack, Decay, Sustain, Release) in un sintetizzatore?", [
        "A modellare come nasce, si mantiene e sfuma una nota nel tempo (da percussiva a lunga e morbida)",
        "A inviare email dallo studio",
        "A scegliere la lingua dello schermo",
        "A salvare il file su vinile"
    ], 0, "Con l'ADSR lo stesso suono può avere un attacco immediato come un basso o lento come un violino."),

    ("06", "q06_08", "Quale celebre album del 1968 di Wendy Carlos fece conoscere il sintetizzatore Moog al grande pubblico?", [
        "Switched-On Bach",
        "Kind of Blue",
        "Donuts",
        "Thriller"
    ], 0, "Wendy Carlos eseguì capolavori di Bach interamente sul sintetizzatore Moog, scalando le classifiche."),

    ("06", "q06_09", "Quale brano del 1977 di Donna Summer, prodotto da Giorgio Moroder, fece nascere la disco elettronica moderna?", [
        "I Feel Love",
        "Mystery Train",
        "West End Blues",
        "bad guy"
    ], 0, "In I Feel Love l'intera base ritmica ipnotica è suonata da un sintetizzatore Moog pilotato da un sequencer."),

    ("06", "q06_10", "Quale famosissimo sintetizzatore digitale del 1983 definì il suono brillante del pop anni Ottanta (piani elettrici, campane)?", [
        "Yamaha DX7",
        "Fonografo Edison",
        "Violino Stroh",
        "Studer J37"
    ], 0, "Lo Yamaha DX7 a sintesi FM portò timbri digitali cristallini in centinaia di successi degli anni Ottanta."),

    ("06", "q06_11", "Che cosa trasmette il protocollo MIDI nato nel 1983?", [
        "Solo istruzioni digitali (quale nota, forza e durata), MAI il suono audio",
        "Esclusivamente il segnale audio registrato da un microfono",
        "Video ad alta definizione",
        "Solo testi di canzoni"
    ], 0, "Il MIDI è come una partitura digitale in tempo reale: dice agli strumenti cosa suonare, senza trasportare audio."),

    ("06", "q06_12", "Qual è un grande vantaggio pratico di registrare una melodia in MIDI?", [
        "Si può cambiare lo strumento/timbro o correggere una nota sbagliata anche dopo aver suonato",
        "Il cavo MIDI registra anche la voce del cantante",
        "Non serve avere alcun sintetizzatore o computer per sentire il suono",
        "Il brano non può più essere modificato"
    ], 0, "Come nella clip 'Otto note, due timbri', gli stessi dati MIDI possono far suonare strumenti completamente diversi."),

    ("06", "q06_13", "Quale gruppo rock ha reso celebri gli assoli di Minimoog in Shine On You Crazy Diamond e le sequenze di On the Run?", [
        "Pink Floyd",
        "Original Dixieland Jazz Band",
        "Public Enemy",
        "Gang Starr"
    ], 0, "I Pink Floyd usarono Minimoog e EMS Synthi AKS per creare paesaggi elettronici iconici."),

    ("06", "q06_14", "Quale celebre organo elettromeccanico del 1935, spesso abbinato all'altoparlante rotante Leslie, segnò gospel, jazz e rock?", [
        "Organo Hammond",
        "Clavicembalo",
        "Fairlight CMI",
        "Fonautografo"
    ], 0, "L'organo Hammond, unito al suono avvolgente della cassa rotante Leslie, divenne un classico del Novecento."),

    ("06", "q06_15", "Quale tra queste affermazioni sul protocollo MIDI è corretta?", [
        "Il cavo MIDI trasporta direttamente la voce registrata da un microfono a condensatore",
        "Il MIDI è stato inventato nel 1877 da Thomas Edison",
        "Il MIDI funziona solo su cilindri di cera",
        "Un file MIDI contiene fotografie delle copertine degli album"
    ], 4, "Nessuna delle quattro opzioni è corretta: il MIDI è nato nel 1983 e trasporta unicamente comandi numerici musicali (non audio)."),

    # ==================== CAPITOLO 07 — CAMPIONAMENTO E RIUSO (15) ====================
    ("07", "q07_01", "Che cosa significa 'campionare' (sampling) nella produzione musicale?", [
        "Prendere un frammento di suono già registrato per trasformarlo e inserirlo in un nuovo brano",
        "Suonare uno spartito classico senza microfoni",
        "Cancellare tutti i vecchi dischi in vinile",
        "Abbassare il volume della radio"
    ], 0, "Il campionamento trasforma frammenti di vecchi dischi o suoni registrati in mattoni per nuove composizioni."),

    ("07", "q07_02", "In quale isola nacque tra fine anni Sessanta e anni Settanta la cultura del Dub e del remix dal vivo sul mixer?", [
        "In Giamaica (a Kingston)",
        "In Islanda",
        "In Groenlandia",
        "In Giappone"
    ], 0, "I Sound System giamaicani e pionieri come King Tubby e Lee 'Scratch' Perry inventarono il Dub svuotando e remixando le tracce."),

    ("07", "q07_03", "Che cosa inventò DJ Kool Herc l'11 agosto 1973 nel Bronx usando due copie dello stesso disco su due giradischi?", [
        "Il breakbeat continuo (prolungando all'infinito la parte ritmica di batteria di un brano funk)",
        "Il primo Compact Disc",
        "L'Auto-Tune",
        "Il pianoforte a coda"
    ], 0, "Passando da un giradischi all'altro sul solo assolo di batteria ('break'), DJ Kool Herc fece nascere l'Hip-Hop."),

    ("07", "q07_04", "Quale leggendario brano di James Brown (1970) contiene il giro di batteria più campionato nella storia della musica?", [
        "Funky Drummer",
        "Vesti la giubba",
        "Chiaro di luna",
        "I Feel Love"
    ], 0, "L'assolo di batteria di Clyde Stubblefield in Funky Drummer è stato campionato in migliaia di brani."),

    ("07", "q07_05", "Quale DJ pioniere perfezionò la tecnica di precisione sul giradischi chiamata 'Quick Mix Theory'?", [
        "Grandmaster Flash",
        "Bartolomeo Cristofori",
        "Guido d'Arezzo",
        "Pierre Schaeffer"
    ], 0, "Grandmaster Flash usò cuffie e segni sul vinile per tagliare e mettere a tempo i break con precisione millimetrica."),

    ("07", "q07_06", "Che cos'era il Fairlight CMI (1979)?", [
        "Uno dei primi grandi campionatori digitali, costosissimo, con schermo verde e penna ottica",
        "Un microfono portatile economico",
        "Un violino acustico con tromba",
        "Un disco a 78 giri"
    ], 0, "Il Fairlight CMI portò il campionamento digitale negli studi di artisti come Peter Gabriel e Kate Bush."),

    ("07", "q07_07", "Quali due famose macchine da tavolo resero il campionamento accessibile ai producer hip-hop tra il 1987 e il 1988?", [
        "E-mu SP-1200 e Akai MPC60",
        "Fonografo Edison e Grammofono Berliner",
        "Theremin e Organo Hammond",
        "Clavicembalo e Monocordo"
    ], 0, "L'E-mu SP-1200 e l'Akai MPC60 (con i suoi 16 pad in gomma) sono le macchine simbolo della Golden Age hip-hop."),

    ("07", "q07_08", "Perché i producer campionavano i vinili a 45 giri dentro l'SP-1200 per poi rallentarli nella macchina?", [
        "Per risparmiare la pochissima memoria (10 secondi) e ottenere quel tipico suono caldo e ruvido",
        "Perché l'SP-1200 non aveva i tasti per suonare",
        "Perché volevano che il brano finisse in 5 secondi",
        "Perché il vinile a 33 giri non si poteva ascoltare"
    ], 0, "Il limite di memoria di 10 secondi portò a un trucco tecnico diventato la firma timbrica del boom-bap."),

    ("07", "q07_09", "Che cosa si intende per 'Chopping' (come nello stile di DJ Premier in Mass Appeal)?", [
        "Tagliare un campione in piccoli frammenti, assegnarli ai pad e risuonarli in un ordine completamente nuovo",
        "Usare una canzone altrui intera dall'inizio alla fine senza toccarla",
        "Spegnere la batteria durante il ritornello",
        "Aumentare il riverbero sulla voce"
    ], 0, "Con il chopping il produttore smonta e ricompone i suoni originali come un nuovo strumento."),

    ("07", "q07_10", "Quale celebre producer hip-hop (autore di Donuts, 2006) rivoluzionò il ritmo suonando sull'MPC senza quantizzazione rigida?", [
        "J Dilla",
        "Enrico Caruso",
        "Johann Sebastian Bach",
        "Emile Berliner"
    ], 0, "J Dilla disattivava la griglia rigida dell'MPC per creare un groove umano, elastico e personale."),

    ("07", "q07_11", "Come utilizzavano il campionamento i Public Enemy in brani come Fight the Power (1989)?", [
        "Sovrapponendo decine di frammenti sonori, sirene e fiati fino a creare un potente collage politico",
        "Usando una sola nota di arpa classica",
        "Evitando completamente qualsiasi campione",
        "Registrando solo canti gregoriani"
    ], 0, "Il team Bomb Squad costruiva un muro sonoro densissimo stratificando decine di campioni diversi."),

    ("07", "q07_12", "Che cosa permette di fare il 'Time-Stretching' digitale rispetto al vecchio nastro analogico?", [
        "Cambiare la velocità di un campione senza alterarne l'intonazione (pitch)",
        "Cancellare la voce da qualsiasi brano",
        "Stampare un disco in gommalacca",
        "Cambiare il nome dell'artista sul disco"
    ], 0, "Nel digitale il tempo e l'intonazione possono essere modificati in modo indipendente."),

    ("07", "q07_13", "Qual è la differenza, nel diritto d'autore, tra 'campionamento diretto' e 'interpolazione'?", [
        "Il campionamento usa l'audio originale del disco; l'interpolazione fa risuonare la melodia da nuovi musicisti",
        "Il campionamento è sempre gratis; l'interpolazione è sempre vietata",
        "Non c'è nessuna differenza tra i due termini",
        "L'interpolazione si usa solo per le fotografie"
    ], 0, "Risuonando la parte (interpolazione) si paga solo il diritto sulla composizione e non quello sul master originale."),

    ("07", "q07_14", "Chi progettò insieme ad Akai i celebri 16 pad e lo 'swing' della MPC60?", [
        "Roger Linn",
        "Bartolomeo Cristofori",
        "Thomas Edison",
        "Fred Gaisberg"
    ], 0, "Roger Linn disegnò l'interfaccia a 16 pad sensibili al tocco diventata lo standard della produzione beatmaking."),

    ("07", "q07_15", "Quale tra queste affermazioni sull'E-mu SP-1200 (1987) è corretta?", [
        "Aveva una memoria interna infinita su cloud Internet",
        "Fu costruito nel 1700 da Bartolomeo Cristofori",
        "Era un microfono a condensatore valvolare",
        "Funzionava solo leggendo partiture scritte a mano"
    ], 4, "Nessuna delle quattro opzioni è corretta: l'SP-1200 era un campionatore digitale a 12-bit con soli 10 secondi di memoria."),

    # ==================== CAPITOLO 08 — AUDIO DIGITALE, DAW E AUTO-TUNE (15) ====================
    ("08", "q08_01", "Come viene memorizzato il suono nel formato audio digitale?", [
        "Come una rapidissima sequenza di numeri (campioni) che fotografano l'onda sonora migliaia di volte al secondo",
        "Come un solco fisico scavato nella cera",
        "Come polvere di ferro su nastro",
        "Come note disegnate a mano su pergamena"
    ], 0, "Il convertitore misura il suono migliaia di volte al secondo trasformandolo in dati numerici."),

    ("08", "q08_02", "Qual è la frequenza di campionamento standard di un Compact Disc (CD)?", [
        "44.100 campioni al secondo (44,1 kHz)",
        "10 campioni al secondo",
        "500 campioni al secondo",
        "1 campione ogni minuto"
    ], 0, "Per coprire tutto ciò che l'orecchio umano sente (fino a 20 kHz), lo standard CD è fissato a 44,1 kHz."),

    ("08", "q08_03", "Che cosa riguarda la 'Risoluzione in bit' (Bit Depth, es. 16-bit o 24-bit) nell'audio digitale?", [
        "La precisione dei livelli di volume e la pulizia rispetto al rumore di fondo",
        "La velocità in BPM della canzone",
        "Il colore dello schermo del computer",
        "Il numero di strumenti collegati al mixer"
    ], 0, "Più bit ci sono, più sfumature di volume si possono registrare in modo pulito e senza fruscio."),

    ("08", "q08_04", "Che cosa succede al suono se si riduce volontariamente la risoluzione a 4-bit o 8-bit ('Bitcrushing')?", [
        "Il suono diventa ruvido, sporco e 'pixelato', un effetto lo-fi spesso usato in elettronica",
        "Il suono diventa più limpido di un concerto dal vivo",
        "Il brano si trasforma in musica classica",
        "Il volume si azzera completamente"
    ], 0, "Ridurre drasticamente i bit crea una distorsione digitale a scalini usata creativamente come timbro lo-fi."),

    ("08", "q08_05", "Che cos'è una DAW (Digital Audio Workstation), come Pro Tools, Logic Pro, Cubase o Ableton Live?", [
        "Il software centrale sul computer per registrare, tagliare, mixare e produrre musica",
        "Un tipo di microfono da palco",
        "Un giradischi a manovella",
        "Un cavo audio bilanciato"
    ], 0, "La DAW racchiude dentro un computer l'intero studio di registrazione, il mixer, gli effetti e gli strumenti."),

    ("08", "q08_06", "Che cos'è la 'latenza' quando si registra con un computer e una scheda audio?", [
        "Il piccolo ritardo tra il momento in cui si canta/suona e il momento in cui si risente il suono in cuffia",
        "La durata totale dell'album",
        "Il volume massimo degli altoparlanti",
        "Il costo mensile di un abbonamento streaming"
    ], 0, "Impostando un buffer basso in registrazione si riduce la latenza per suonare a tempo in cuffia."),

    ("08", "q08_07", "Quale innovazione portarono i plug-in VST introdotti da Steinberg nel 1996?", [
        "Permisero di usare effetti e sintetizzatori virtuali direttamente dentro il computer senza hardware costosi",
        "Impedirono di usare il mouse nella musica",
        "Sostituirono i computer con i cilindri di Edison",
        "Vietarono la registrazione della voce"
    ], 0, "Con i VST un intero studio pieno di compressori, riverberi e synth diventò software caricabile in un portatile."),

    ("08", "q08_08", "Per quale caratteristica è diventato famosissimo il software Ableton Live (2001)?", [
        "Per la vista a griglia (Session View) e l'adattamento del tempo in tempo reale, perfetto anche dal vivo",
        "Perché può registrare solo un secondo di audio",
        "Perché funziona solo senza schermo",
        "Perché stampa dischi in vinile"
    ], 0, "Ableton Live ha unito la produzione in studio e la performance dal vivo su un'unica interfaccia elastica."),

    ("08", "q08_09", "Che cosa si intende per 'editing non distruttivo' e 'comping' in una DAW?", [
        "Tagliare e combinare le parti migliori di diverse registrazioni senza mai rovinare i file originali",
        "Tagliare fisicamente i cavi con le forbici",
        "Cancellare definitivamente ogni errore senza poter tornare indietro",
        "Registrare tutto dal vivo in un solo tentativo"
    ], 0, "Nel digitale si può provare, tagliare, spostare e tornare indietro all'infinito con un semplice clic."),

    ("08", "q08_10", "Da chi è stato creato l'Auto-Tune nel 1997?", [
        "Dall'ingegnere Andy Hildebrand",
        "Da Thomas Edison",
        "Da Ludwig van Beethoven",
        "Da DJ Kool Herc"
    ], 0, "Andy Hildebrand applicò alla voce gli algoritmi di analisi delle onde che usava in geofisica."),

    ("08", "q08_11", "Quale famosissima hit del 1998 di Cher trasformò l'Auto-Tune da correttore invisibile a effetto vocale robotico?", [
        "Believe",
        "Mystery Train",
        "So What",
        "Funky Drummer"
    ], 0, "Portando la velocità di correzione al massimo (zero), Believe di Cher inaugurò il celebre effetto vocale dell'Auto-Tune."),

    ("08", "q08_12", "Come hanno usato l'Auto-Tune artisti contemporanei come Kanye West (Heartless) e T-Pain?", [
        "Come una scelta stilistica ed espressiva dichiarata, come se fosse uno strumento sulla voce",
        "Solo per registrare rumori ambientali senza canto",
        "Per trasformare le voci in partiture scritte",
        "Tenendolo sempre spento in tutti i loro dischi"
    ], 0, "L'Auto-Tune estremo è diventato un colore espressivo autonomo nel pop, nell'R&B e nella trap."),

    ("08", "q08_13", "Che cosa dimostra il successo mondiale di Billie Eilish e Finneas (es. bad guy, 2019)?", [
        "Che oggi si può produrre un album di altissimo livello in una cameretta ('Bedroom Pop') con pochi strumenti essenziali",
        "Che senza uno studio da un milione di euro non si può pubblicare un disco",
        "Che la voce sussurrata non può essere registrata in digitale",
        "Che i software musicali non servono più"
    ], 0, "Con un portatile, Logic Pro e un microfono nella loro camera da letto hanno vinto i Grammy trasformando l'intimità in stile."),

    ("08", "q08_14", "Quale storico software lanciato da Digidesign nel 1991 è diventato per decenni lo standard degli studi professionali?", [
        "Pro Tools",
        "Mellotron",
        "Fonautografo",
        "Odhecaton"
    ], 0, "Pro Tools ha guidato il passaggio degli studi professionali dal nastro magnetico alla registrazione digitale multitraccia."),

    ("08", "q08_15", "Quale tra queste affermazioni sull'audio digitale e sulle DAW è corretta?", [
        "Per usare una DAW moderna è obbligatorio collegare un grammofono a manovella del 1887",
        "L'Auto-Tune fu inventato a Venezia nel 1501 da Ottaviano Petrucci",
        "In una DAW è impossibile annullare un taglio sbagliato",
        "L'audio digitale non può essere ascoltato in cuffia"
    ], 4, "Nessuna delle quattro opzioni è corretta: le DAW moderne lavorano interamente in digitale con editing non distruttivo e Auto-Tune è del 1997.")
]

# Verify counts
by_chap = {}
for q in QUESTIONS:
    by_chap.setdefault(q[0], []).append(q)

assert len(QUESTIONS) == 120, f"Expected 120 questions, got {len(QUESTIONS)}"
for ch, items in sorted(by_chap.items()):
    assert len(items) == 15, f"Chapter {ch} has {len(items)} questions"
    none_cnt = sum(1 for x in items if x[4] == 4)
    print(f"  Chapter {ch}: {len(items)} questions (E-correct: {none_cnt})")

db_out = {
    "course": "Laboratorio di Innovazione e Tecnologia Musicale (LITM) — Tecnologia e Creatività",
    "version": "4.2.0-simplified",
    "total_questions": len(QUESTIONS),
    "questions_per_chapter": 15,
    "exam_draw_per_chapter": 2,
    "exam_total_questions": 16,
    "timer_minutes": 25,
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

# Build MD and HTML master copies
CHAPTER_TITLES = {
    "01": "CAPITOLO 01 — Musica, tecnica e creatività: le origini",
    "02": "CAPITOLO 02 — Dalla tradizione orale alla notazione musicale",
    "03": "CAPITOLO 03 — La nascita della registrazione sonora",
    "04": "CAPITOLO 04 — Nastro magnetico, montaggio e studio di registrazione",
    "05": "CAPITOLO 05 — Laboratorio in studio: ascolto, segnale e costruzione del suono",
    "06": "CAPITOLO 06 — Strumenti elettronici, sintetizzatori e MIDI",
    "07": "CAPITOLO 07 — Campionamento, remix e cultura del riuso",
    "08": "CAPITOLO 08 — Audio digitale, DAW e home studio"
}
LETTERS = ["A", "B", "C", "D", "E"]

md_lines = [
    "# BANCA DATI ESAME UFFICIALE LITM — 120 DOMANDE SEMPLIFICATE E RISPOSTE ESATTE (15 PER CAPITOLO)",
    "**Corso:** Laboratorio di Innovazione e Tecnologia Musicale (LITM) — Tecnologia e Creatività",
    "**Docente:** Prof. Giacomo Zavattoni · LIMEC SSML Milano (A.A. 2026/2027)",
    "**Regole d'Esame:** Estrazione randomizzata di **16 domande** (2 per capitolo) · **Timer:** 25 minuti · **Voto:** 0–100 (6,25 punti per risposta esatta, sufficienza 60/100, zero penalità) · **5 Opzioni** (A–D rimescolate + E fissa *Nessuna delle risposte precedenti*).",
    ""
]

g_num = 1
for ch in sorted(by_chap.keys()):
    md_lines.append(f"## {CHAPTER_TITLES[ch]} (15 Domande)")
    md_lines.append("")
    for idx, q in enumerate(by_chap[ch], start=1):
        opts = q[3] + ["Nessuna delle risposte precedenti"]
        c_idx = q[4]
        md_lines.append(f"### {g_num}. [{q[1].upper()} | Cap. {ch} · Q.{idx}/15] {q[2]}")
        for o_i, opt in enumerate(opts):
            if o_i == c_idx:
                md_lines.append(f"- **{LETTERS[o_i]}) {opt} ✅ [RISPOSTA ESATTA]**")
            else:
                md_lines.append(f"- {LETTERS[o_i]}) {opt}")
        md_lines.append(f"- *Nota:* {q[5]}")
        md_lines.append("")
        g_num += 1

(BASE / "BANCA_DATI_ESAME_120_DOMANDE.md").write_text("\n".join(md_lines), encoding="utf-8")

# 2. Update sim_exam.html cleanly by replacing ALL_QUESTIONS JSON array
sim_p = PUBLIC_SIMS / "sim_exam.html"
stxt = sim_p.read_text(encoding="utf-8")
new_q_json = json.dumps(db_out["questions"], ensure_ascii=False)
stxt_new = re.sub(r'const ALL_QUESTIONS = \[.*?\];', lambda _: f'const ALL_QUESTIONS = {new_q_json};', stxt, count=1, flags=re.S)
assert stxt_new != stxt, "Failed to replace ALL_QUESTIONS in sim_exam.html!"
sim_p.write_text(stxt_new, encoding="utf-8")
(ROOT_SIMS / "sim_exam.html").write_text(stxt_new, encoding="utf-8")
print("Updated databases/exam_questions.json, BANCA_DATI_ESAME_120_DOMANDE.md, and sim_exam.html!")

# 3. Update test-esame.mdx: REMOVE "## Struttura del Pool di 120 Domande (15 per Capitolo)" and apply clean Stitch Hero header!
test_esame_mdx = """---
title: "Simulazione d'Esame e Test di Autovalutazione"
description: "Simulatore ufficiale della prova scritta a risposta multipla (16 domande randomizzate, 2 per capitolo, timer 25 minuti, voto da 0 a 100)"
tableOfContents: false
---

<div class="litm-chapter-banner litm-stitch-hero">
<div class="litm-chapter-eyebrow">PROVA SCRITTA &amp; AUTOVALUTAZIONE · LABORATORIO LITM</div>
<h1 class="litm-chapter-main-title">Simulazione d'Esame e Test di Preparazione</h1>
<p class="litm-chapter-lead">Metti alla prova la tua preparazione con la simulazione ufficiale: 16 domande estratte a sorte (2 per capitolo), 4 opzioni più «Nessuna delle risposte precedenti», timer da 25 minuti e voto in centesimi.</p>
<div class="litm-hero-chips">
<span class="litm-meta-chip"><span class="material-symbols-outlined is-primary">quiz</span> 16 Domande Random (2 per capitolo)</span>
<span class="litm-meta-chip"><span class="material-symbols-outlined is-secondary">timer</span> Timer Ufficiale: 25:00</span>
<span class="litm-meta-chip"><span class="material-symbols-outlined is-tertiary">verified</span> Scala 0–100 (Sufficienza 60/100)</span>
</div>
</div>

<div class="litm-callout litm-callout-tip"><strong>Regolamento della Simulazione Ufficiale:</strong> La prova estrae casualmente <strong>16 domande (2 per ciascuno degli 8 capitoli del corso)</strong>. Il punteggio va da <strong>0 a 100 punti</strong> (<strong>6,25 punti</strong> per risposta esatta, nessuna penalità per gli errori, sufficienza <strong>60/100</strong>) con un <strong>timer ufficiale di 25 minuti</strong> (allo scadere la prova viene valutata automaticamente). Dal menu a tendina puoi anche scegliere la modalità <strong>Allenamento per singolo Capitolo</strong>.</div>

<div style="margin: 1.5rem 0;">
  <iframe src="/audiocorso/simulators/sim_exam.html" style="width: 100%; height: 1180px; border: 1px solid #414753; border-radius: 14px; background: #10141a; box-shadow: 0 12px 32px rgba(0, 0, 0, 0.45);" title="Simulatore d'Esame LITM"></iframe>
</div>
"""

(DOCS / "test-esame.mdx").write_text(test_esame_mdx, encoding="utf-8")
print("Updated test-esame.mdx (removed 'Struttura del Pool di 120 Domande')!")
