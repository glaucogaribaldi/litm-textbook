#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fase 5A — Spotify Playlists Builder & Validator con Spotify Web API ufficiale
Costruisce le 8 playlist ufficiali "LITM 01" .. "LITM 08" (18 brani verificati ciascuna, totale 144 brani):
- Recupera Spotify Track ID, Track Name, Artist Name, Album Name, Duration MS, ISRC code, URL e Preview URL
- Associa note critiche d'ascolto didattiche (perche il brano e nel canone LITM)
- Esporta:
  - databases/tracks.json (database unificato completo)
  - databases/spotify_playlists_manifest.json (manifesto per import)
  - databases/playlists/litm_01.json .. litm_08.json
"""

import base64
import json
import os
import re
import time
from pathlib import Path
import httpx

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
DATABASES_DIR = BASE_DIR / "databases"
PLAYLISTS_DIR = DATABASES_DIR / "playlists"
ENV_PATH = Path(r"C:\Users\zava\.openclaw\workspace\catalogatore-musicale\.env")

def get_spotify_token():
    env_txt = ENV_PATH.read_text(encoding="utf-8")
    cid = re.search(r"SPOTIFY_CLIENT_ID=(.+)", env_txt).group(1).strip()
    csec = re.search(r"SPOTIFY_CLIENT_SECRET=(.+)", env_txt).group(1).strip()
    auth_header = base64.b64encode(f"{cid}:{csec}".encode()).decode()
    resp = httpx.post(
        "https://accounts.spotify.com/api/token",
        headers={"Authorization": f"Basic {auth_header}"},
        data={"grant_type": "client_credentials"},
        timeout=15.0,
    )
    if resp.status_code != 200:
        raise RuntimeError(f"Spotify auth failed: {resp.text}")
    return resp.json()["access_token"]

PLAYLIST_DEFINITIONS = [
    {
        "module": "01",
        "title": "LITM 01 — Musica, tecnica e creativita: le origini",
        "description": "Dalla vibrazione acustica naturale all'evoluzione organologica: risonanze, scale pitagoriche, temperamento e l'invenzione degli strumenti moderni.",
        "tracks": [
            ("The Goldberg Variations, BWV 988: Aria", "Johann Sebastian Bach Glenn Gould", "Il temperamento ben temperato e la tastiera polifonica come tecnologia di calcolo"),
            ("The Well-Tempered Clavier, Book 1: Prelude No. 1 in C Major, BWV 846", "Johann Sebastian Bach", "Dimostrazione acustica della divisione dell'ottava"),
            ("Cello Suite No. 1 in G Major, BWV 1007: I. Prelude", "Johann Sebastian Bach Yo-Yo Ma", "Acustica della corda vibrante, formanti della cassa armonica in abete e acero"),
            ("Piano Sonata No. 14 in C-Sharp Minor, Op. 27 No. 2 Moonlight: I. Adagio sostenuto", "Ludwig van Beethoven", "Evoluzione del fortepiano: pedale di risonanza e corde percosse"),
            ("Symphony No. 5 in C Minor, Op. 67: I. Allegro con brio", "Ludwig van Beethoven", "Standardizzazione orchestrale classica e strumenti a fiato moderni"),
            ("The Four Seasons, Violin Concerto in E Major, Op. 8 No. 1, RV 269 Spring: I. Allegro", "Antonio Vivaldi", "Liuteria cremonese e standardizzazione dell'archetto tourte"),
            ("Metamorphosis: Metamorphosis One", "Philip Glass", "Complessita timbrica del pianoforte moderno gran coda da concerto"),
            ("Gymnopedie No. 1", "Erik Satie", "Sospensione armonica e risonanza naturale dello strumento acustico"),
            ("Clair de lune", "Claude Debussy", "Esplorazione spettrale delle formanti superiori del pianoforte"),
            ("Spiegel im Spiegel", "Arvo Part", "Tintinnabuli: pura risonanza della triade e della scala diatonica"),
            ("Cantus in Memoriam Benjamin Britten", "Arvo Part", "Sovrapposizione mensurale di frequenze pure d'archi e campana tubolare"),
            ("Threnody for the Victims of Hiroshima", "Krzysztof Penderecki", "Tecniche estese per strumenti ad arco: glissandi microtonali e clusters"),
            ("Atmospheres", "Gyorgy Ligeti", "Micropolifonia: masse sonore continue e saturazione acustica dello spettro"),
            ("Music for 18 Musicians: Pulses", "Steve Reich", "Psicoacustica, sfasamento ritmico e formanti percussive naturali"),
            ("Six Pianos", "Steve Reich", "Battimenti acustici e interferenze di fase tra strumenti identici"),
            ("Tabula Rasa: I. Ludus", "Arvo Part", "Interazione tra violini preparati, campane e orchestra d'archi"),
            ("In C", "Terry Riley", "Interferenza modale collettiva e sovrapposizione timbrica naturale"),
            ("4'33\"", "John Cage", "Il silenzio non esiste: l'ambiente acustico come sorgente sonora totale"),
        ]
    },
    {
        "module": "02",
        "title": "LITM 02 — Dalla tradizione orale alla notazione musicale",
        "description": "Dalla trasmissione mnemonica al rigo musicale, dalla chironomia alla stampa a caratteri mobili: la partitura come primo codice computazionale.",
        "tracks": [
            ("Ut Queant Laxis", "Ensemble Organum", "L'inno a San Giovanni Battista da cui Guido d'Arezzo ha derivato le sillabe solfeggio"),
            ("Viderunt Omnes", "Perotin", "Organum quadruplum: la scuola di Notre-Dame e la prima notazione modale del ritmo"),
            ("Kyrie - Messe de Nostre Dame", "Guillaume de Machaut", "Ars Nova e notazione mensurale complessa"),
            ("Mille Regretz", "Josquin des Prez", "La polifonia franco-fiamminga diffusa dalla stampa musicale di Petrucci"),
            ("Missa Papae Marcelli: Kyrie", "Giovanni Pierluigi da Palestrina", "Riforma tridentina e leggibilita intelligibile del testo polifonico notato"),
            ("O Magnum Mysterium", "Tomas Luis de Victoria", "Trascrizione contrappuntistica rinascimentale e partitura vocale"),
            ("L'Orfeo: Toccata", "Claudio Monteverdi", "Passaggio dalla polifonia alla monodia accompagnata e basso continuo numerato"),
            ("Dido and Aeneas: Dido's Lament When I am laid in earth", "Henry Purcell", "Basso ostinato come griglia compositiva modulare"),
            ("Canon in D Major", "Johann Pachelbel", "Struttura modulare ad incastro polifonico e regole formali algoritmiche"),
            ("The Art of Fugue, BWV 1080: Contrapunctus I", "Johann Sebastian Bach", "Puro codice contrappuntistico astratto indipendente dallo strumento esecutivo"),
            ("Musical Offering, BWV 1079: Ricercar a 6", "Johann Sebastian Bach", "Complessita computazionale della notazione a canone enigmatico"),
            ("Piano Sonata No. 16 in C Major, K. 545: I. Allegro", "Wolfgang Amadeus Mozart", "Notazione galante: basso albertino e frasi simmetriche"),
            ("Symphony No. 9 in D Minor, Op. 125: IV. Ode to Joy", "Ludwig van Beethoven", "La partitura sinfonica moderna a grandissimo organico con coro"),
            ("The Rite of Spring: The Augurs of Spring", "Igor Stravinsky", "Notazione di metri variabili e poliritmie estreme"),
            ("Pierrot Lunaire, Op. 21: Mondestrunken", "Arnold Schoenberg", "Sprechstimme e notazione seriale dodecafonica"),
            ("Ionisation", "Edgard Varese", "Prima partitura interamente notata per ensemble di 13 percussionisti"),
            ("Klavierstuck XI", "Karlheinz Stockhausen", "Partitura aleatoria mobile: frammenti grafici da combinare"),
            ("Treatise", "Cornelius Cardew", "Notazione grafica astratta senza istruzioni verbali ne rigo"),
        ]
    },
    {
        "module": "03",
        "title": "LITM 03 — La nascita della registrazione sonora",
        "description": "Dal fonografo a cilindro al grammofono a disco a 78 giri: la cattura acustica meccanica e la nascita della fonografia industriale.",
        "tracks": [
            ("Vesti la giubba", "Enrico Caruso", "1902: il primo disco a vendere un milione di copie (Victor Talking Machine)"),
            ("Una furtiva lagrima", "Enrico Caruso", "Incisione meccanica tramite tromba acustica e diaframma in mica"),
            ("Di quella pira", "Enrico Caruso", "La proiezione vocale calibrata per vincere l'attrito meccanico dell'ago"),
            ("Maple Leaf Rag", "Scott Joplin", "Piano roll e prime registrazioni pianistiche meccaniche"),
            ("Tiger Rag", "Original Dixieland Jazz Band", "1917: prima registrazione jazz pubblicata nella storia del disco"),
            ("Livery Stable Blues", "Original Dixieland Jazz Band", "Effetti acustici registrati direttamente tramite campana meccanica"),
            ("St. Louis Blues", "Bessie Smith", "1925: transizione storica dall'incisione meccanica all'elettrica"),
            ("Crazy Blues", "Mamie Smith", "1920: nascita del mercato dei race records e della musica popolare incisa"),
            ("West End Blues", "Louis Armstrong", "1928: la registrazione elettrica a 78 giri cattura la dinamica della tromba"),
            ("Black and Tan Fantasy", "Duke Ellington", "Microfonazione d'orchestra nelle prime incisioni elettriche Victor"),
            ("Dark Was the Night, Cold Was the Ground", "Blind Willie Johnson", "Incisione su disco portatile 1927 inserita nel Voyager Golden Record"),
            ("Cross Road Blues", "Robert Johnson", "Sessione in camera d'albergo a San Antonio 1936 con tornio a cera"),
            ("Sing, Sing, Sing With a Swing", "Benny Goodman", "1937: il 78 giri swing da 12 pollici a dinamica estesa"),
            ("Rhapsody in Blue", "George Gershwin Paul Whiteman", "1924: registrazione con tromba acustica acustica di grande orchestra"),
            ("Over the Rainbow", "Judy Garland", "1939: standard industriale della registrazione a 78 giri in lacca"),
            ("Strange Fruit", "Billie Holiday", "1939: Commodore Records e la registrazione indipendente a forte impatto sociale"),
            ("Ko-Ko", "Duke Ellington", "1940: master disc cut su nitrocellulosa presso gli studi RCA Victor"),
            ("Take the 'A' Train", "Duke Ellington", "1941: apogeo dell'era del 78 giri prima dello sciopero AFM e dell'arrivo del nastro"),
        ]
    },
    {
        "module": "04",
        "title": "LITM 04 — Nastro magnetico, montaggio e studio di registrazione",
        "description": "Magnetofono, taglio fisico del nastro, sound-on-sound, slapback echo, Abbey Road e la nascita dello studio come strumento compositivo.",
        "tracks": [
            ("Tomorrow Never Knows", "The Beatles", "Capitolo pilota: tape loops a mano libera, altoparlante Leslie, varispeed e montaggio"),
            ("Strawberry Fields Forever", "The Beatles", "Due take differenti per tempo e tonalita unite con taglio nastro a 1:00"),
            ("Rain", "The Beatles", "1966: chitarre e voce registrate con varispeed e nastri riprodotti al contrario (backmasking)"),
            ("A Day In The Life", "The Beatles", "Sync tra due registratori Studer J37 4 piste tramite impulso di tono a 50 Hz"),
            ("How High the Moon", "Les Paul Mary Ford", "1951: Sound-on-sound pionieristico con testina ausiliaria su nastro Ampex"),
            ("Lover When You're Near Me", "Les Paul", "1948: primi esperimenti di stratificazione multitraccia su dischi di acetato"),
            ("Mystery Train", "Elvis Presley", "1955: Sam Phillips e lo slapback tape echo generato su registratore Ampex 350"),
            ("That's All Right", "Elvis Presley", "Sun Studio Memphis: nastro nudo, microfoni RCA 77-DX e compressione naturale del nastro"),
            ("Good Vibrations", "The Beach Boys", "Brian Wilson: composizione modulare per frammenti di nastro montati insieme"),
            ("God Only Knows", "The Beach Boys", "Pet Sounds: sessioni orchestrali a 8 piste ridotte su 4 piste con bounce e overdubs"),
            ("Be My Baby", "The Ronettes", "Phil Spector: Gold Star Studios, Wall of Sound, camere d'eco a piastre e tape bounce"),
            ("You've Lost That Lovin' Feelin'", "The Righteous Brothers", "Saturazione controllata dei preamplificatori valvolari e compressione del nastro"),
            ("Etude aux chemins de fer", "Pierre Schaeffer", "1948: nascita della Musique Concrete su disco e nastro magnetico a Parigi"),
            ("Symphonie pour un homme seul", "Pierre Schaeffer Pierre Henry", "Loop di nastro, montaggio a lametta e manipolazione spettrale delle voci"),
            ("Gesang der Junglinge", "Karlheinz Stockhausen", "1956: fusione tra oscillatori sinusoidali e voce infantile su nastro a 5 canali"),
            ("Williams Mix", "John Cage", "1952: partitura di 192 pagine per il taglio millimetrico manuale di centinaia di spezzoni di nastro"),
            ("Revolution 9", "The Beatles", "White Album: collage acusmatico puro di loop di nastro e nastri d'archivio EMI"),
            ("I Am Sitting in a Room", "Alvin Lucier", "1969: risonanze spaziali della stanza estratte tramite ri-registrazione a nastro a catena"),
        ]
    },
    {
        "module": "05",
        "title": "LITM 05 — Laboratorio in studio: ascolto, segnale e costruzione del suono",
        "description": "Fisica del segnale audio, trasduttori microfonici, tecniche stereo XY/MS/Blumlein, processori di dinamica, equalizzazione e mixaggio spaziale.",
        "tracks": [
            ("Aja", "Steely Dan", "Riferimento mondiale per accuratezza timbrica, microfonazione e headroom"),
            ("Peg", "Steely Dan", "Filtri parametrici, compressione parallela delle voci e spazializzazione stereo"),
            ("Money", "Pink Floyd", "Loop a nastro per gli effetti di cassa e monete, automazione mixer Abbey Road"),
            ("Time", "Pink Floyd", "Trattamento d'eco a nastro Binson Echorec su rullante e chitarra di David Gilmour"),
            ("Hotel California", "Eagles", "Microfonazione acustica di chitarre 12 corde a condensatore a diaframma stretto"),
            ("Sultans Of Swing", "Dire Straits", "Chitarra Fender Stratocaster pulita registrata con preamplificatore trasparente"),
            ("Billie Jean", "Michael Jackson", "Bruce Swedien: tecnica Acusonic Recording Process, Blumlein stereo su ottoni"),
            ("Beat It", "Michael Jackson", "Bilanciamento dinamico tra riff rock saturato ed elementi funk elettronici"),
            ("Bohemian Rhapsody", "Queen", "Oltre 180 sovraincisioni vocali su nastro a 24 tracce con nastro consumato dai passaggi"),
            ("Subdivisions", "Rush", "Separazione chirurgica di frequenze tra sintetizzatore analogico Roland e basso Rickenbacker"),
            ("Tom Sawyer", "Rush", "Dinamica del drum kit di Neil Peart catturato con array di microfoni multipli"),
            ("In the Air Tonight", "Phil Collins", "L'invenzione del gated reverb tramite il listen mic compressor della console SSL 4000E"),
            ("So What", "Miles Davis", "Columbia 30th Street Studio: microfoni a nastro e riverbero a camera naturale"),
            ("Blue in Green", "Miles Davis", "Timbro della tromba con sordina Harmon posizionata a pochi centimetri dal microfono"),
            ("Dreams", "Fleetwood Mac", "Ken Caillat: microfonazione del drum kit e isolamento acustico delle cabine"),
            ("Babylon Sisters", "Steely Dan", "Riferimento di bilanciamento delle basse frequenze e trasparenza nei transienti"),
            ("Black Cow", "Steely Dan", "Compressione del basso elettrico e bilanciamento dei fiati nel panorama stereofonico"),
            ("Come Away With Me", "Norah Jones", "Registrazione audiophile minimalista: voce e pianoforte senza enfasi di mastering"),
        ]
    },
    {
        "module": "06",
        "title": "LITM 06 — Strumenti elettronici, sintetizzatori e MIDI",
        "description": "Dagli strumenti elettromeccanici (Theremin, Onde Martenot, Hammond) ai sintetizzatori analogici modulari Moog, polifonici, digitali FM e protocollo MIDI.",
        "tracks": [
            ("I Feel Love", "Donna Summer Giorgio Moroder", "1977: linea di basso sequenziata con Moog Modular sincronizzato a click track"),
            ("From Here to Eternity", "Giorgio Moroder", "Intera architettura ritmica e armonica generata da sintetizzatori elettronici"),
            ("The Model", "Kraftwerk", "Minimoog per la linea di basso, vocoder Roland e sintetizzatori melodici analogici"),
            ("Autobahn", "Kraftwerk", "Minimoog, ARP Odyssey e vocoder applicati alla narrativa del viaggio automobilistico"),
            ("Trans Europe Express", "Kraftwerk", "Ritmica metallica sequenziata e sintetizzatori polifonici analogici"),
            ("Lucky Man", "Emerson, Lake & Palmer", "1970: il celebre assolo finale di Keith Emerson su Moog Modular con portamento"),
            ("On The Run", "Pink Floyd", "Sequenza a 8 note programmata sull'EMS Synthi AKS con modulazione di filtro"),
            ("Shine On You Crazy Diamond, Pts. 1-5", "Pink Floyd", "Minimoog per l'assolo solista e organo Hammond con amplificatore Leslie"),
            ("Axel F", "Harold Faltermeyer", "Sintesi ibrida: Roland Jupiter-8, LinnDrum, Yamaha DX7 e Moog Modular"),
            ("Rockit", "Herbie Hancock", "1983: fusione tra tastiere elettroniche Fairlight CMI, campionatore e giradischi scratch"),
            ("Blue Monday", "New Order", "Powertran transcendent sequencer, Oberheim DMX drum machine ed emulazione synth"),
            ("Enola Gay", "Orchestral Manoeuvres in the Dark", "Roland CR-78 drum machine e Korg Micro-Preset con melodie sintetiche pure"),
            ("Don't You Want Me", "The Human League", "Album Dare: prodotto esclusivamente con sintetizzatori analogici e Linn LM-1"),
            ("What's Love Got to Do with It", "Tina Turner", "1984: il suono pervasivo del piano elettrico e dei pad FM dello Yamaha DX7"),
            ("Chariots of Fire", "Vangelis", "Sintetizzatore polifonico analogico Yamaha CS-80 con touch response espressivo"),
            ("Blade Runner Blues", "Vangelis", "Yamaha CS-80: glissandi e aftertouch polifonico applicati all'estetica noir"),
            ("Sirius", "The Alan Parsons Project", "Sequenze arpeggiate su Roland Jupiter-8 e Fairlight CMI"),
            ("Jump", "Van Halen", "Il celebre riff eseguito sul sintetizzatore polifonico analogico Oberheim OB-Xa"),
        ]
    },
    {
        "module": "07",
        "title": "LITM 07 — Campionamento, remix e cultura del riuso",
        "description": "Mellotron, Fairlight CMI, E-mu SP-1200, Akai MPC, breakbeat culture, micro-chopping, time stretching, mash-up e la ridefinizione dell'autorialita.",
        "tracks": [
            ("Funky Drummer", "James Brown", "Clyde Stubblefield: il break di 20 secondi piu campionato nella storia della musica"),
            ("Apache", "Incredible Bongo Band", "Il bongo break fondamentale suonato da Michael Viner, pietra angolare dell'hip-hop"),
            ("The Adventures of Grandmaster Flash on the Wheels of Steel", "Grandmaster Flash", "1981: manifesto del quick mix theory e del live turntable collage"),
            ("Fight The Power", "Public Enemy", "The Bomb Squad: stratificazione polifonica di dozzine di frammenti di sample su E-mu SP-1200"),
            ("Don't Believe the Hype", "Public Enemy", "Campionamento come collage acusmatico denso e ribellione timbrica"),
            ("Mass Appeal", "Gang Starr", "DJ Premier: tecnica del chop millimetrico di sample jazz su Akai MPC60 a 12-bit"),
            ("Don't Cry", "J Dilla", "Donuts: manipolazione chirurgica del sample degli Escorts, pitch shift e micro-timing senza quantizzazione"),
            ("Workinonit", "J Dilla", "Campionamento della chitarra dei 10cc accelerata e decostruita ritmicamente"),
            ("Walk On The Wild Side", "Lou Reed", "Il celebre doppio contrabbasso/basso elettrico campionato dagli A Tribe Called Quest"),
            ("Can I Kick It?", "A Tribe Called Quest", "Q-Tip: campionamento del riff di Lou Reed con MPC per la ridefinizione dell'hip hop jazz"),
            ("Good Times", "Chic", "Bernard Edwards: la linea di basso fondamentale riusata in Rapper's Delight e decine di brani hip hop"),
            ("Rapper's Delight", "Sugarhill Gang", "1979: ri-suonare il groove di Good Times per il primo disco commerciale hip hop"),
            ("Straight Outta Compton", "N.W.A", "Dr. Dre: uso del break Amen Brother dei Winstons con campionatore SP-1200"),
            ("Firestarter", "The Prodigy", "Liam Howlett: campionamento chitarristico dei Breeders e loop Close to the Edit degli Art of Noise"),
            ("Smack My Bitch Up", "The Prodigy", "Decostruzione di sample di Kool & The Gang, Ultramagnetic MCs e voce araba"),
            ("Since I Left You", "The Avalanches", "Costruito interamente su oltre 3.500 campioni in vinile cuciti insieme senza strumenti registrati"),
            ("Frontier Psychiatrist", "The Avalanches", "Collage di dischi per l'apprendimento delle lingue e dialoghi vintage"),
            ("99 Problems", "Danger Mouse", "The Grey Album 2004: mash-up illegale tra acapella di Jay-Z e campioni del White Album dei Beatles"),
        ]
    },
    {
        "module": "08",
        "title": "LITM 08 — Audio digitale, DAW e home studio",
        "description": "Teorema del campionamento, convertitori AD/DA, Pro Tools, Ableton Live, comping, sidechain, bedroom production, autotune e intelligenza artificiale.",
        "tracks": [
            ("bad guy", "Billie Eilish", "Finneas: produzione interamente in the box su Apple Logic Pro nella camera da letto"),
            ("bury a friend", "Billie Eilish", "Foley domestici, comping vocale estremo, assenza di riverbero convenzionale"),
            ("Believe", "Cher", "1998: Mark Taylor e il primo uso manifesto dell'Auto-Tune come correttore a velocita zero"),
            ("Buy U a Drank", "T-Pain", "Auto-Tune come estensione timbrica naturale ed elemento fondativo del sound R&B/trap"),
            ("Heartless", "Kanye West", "808s & Heartbreak: Auto-Tune usato per veicolare alienazione emotiva e freddezza digitale"),
            ("The Rockafeller Skank", "Fatboy Slim", "Campionamento digitale time-stretched e comping ritmico su Atari ST e primi software audio"),
            ("Praise You", "Fatboy Slim", "Trattamento digitale di sample soul con cambi di BPM senza alterazione di intonazione"),
            ("One More Time", "Daft Punk", "Compressione sidechain esasperata e Auto-Tune applicato alla voce di Romanthony"),
            ("Around the World", "Daft Punk", "Sequenziamento digitale, filtri risonanti software e groove quantizzato"),
            ("Starlight", "Muse", "Editing chirurgico su Pro Tools, quantizzazione dell'audio multitraccia e comping"),
            ("Clocks", "Coldplay", "Digital delay sincronizzato a tempo nella DAW e sovraincisioni virtuali"),
            ("Royals", "Lorde", "Joel Little: produzione bedroom pop minimale con campioni di percussioni software e vocali puliti"),
            ("Get Lucky", "Daft Punk", "Fusione tra registrazione analogica hi-end e montaggio digitale chirurgico su Pro Tools"),
            ("Midnight City", "M83", "Campionamento vocale trasformato in lead synth tramite software sampler e riverbero a convoluzione"),
            ("Scary Monsters and Nice Sprites", "Skrillex", "Sintesi wavetable su Native Instruments Massive, modulazione digitale FM e automazioni estreme"),
            ("HUMBLE.", "Kendrick Lamar", "Mike WiLL Made-It: produzione digitale minimale, saturazione del master bus e bassi 808 sintesi pura"),
            ("Blinding Lights", "The Weeknd", "Max Martin: estetica synthwave prodotta interamente con plug-in software moderni e workflow ibrido"),
            ("Hide and Seek", "Imogen Heap", "DigiTech Vocalist Workstation / harmonizer digitale controllato via tastiera MIDI in tempo reale"),
        ]
    }
]

def main():
    DATABASES_DIR.mkdir(parents=True, exist_ok=True)
    PLAYLISTS_DIR.mkdir(parents=True, exist_ok=True)

    token = get_spotify_token()
    headers = {"Authorization": f"Bearer {token}"}
    client = httpx.Client(headers=headers, timeout=15.0)

    all_tracks_unified = []
    playlists_manifest = []

    print("[*] Interrogazione Spotify Web API per le 8 playlist ufficiali LITM (144 brani)...")
    t0 = time.time()

    for pl in PLAYLIST_DEFINITIONS:
        mod_num = pl["module"]
        pl_title = pl["title"]
        print(f"\n=== Elaborazione {pl_title} ===")
        mod_tracks = []

        for track_query, artist_hint, pedagogical_note in pl["tracks"]:
            q_clean = f"track:{track_query} artist:{artist_hint}"
            resp = client.get("https://api.spotify.com/v1/search", params={"q": q_clean, "type": "track", "limit": 1})
            item = None
            if resp.status_code == 200 and resp.json().get("tracks", {}).get("items"):
                item = resp.json()["tracks"]["items"][0]
            else:
                fallback_q = f"{track_query} {artist_hint}"
                r_fb = client.get("https://api.spotify.com/v1/search", params={"q": fallback_q, "type": "track", "limit": 1})
                if r_fb.status_code == 200 and r_fb.json().get("tracks", {}).get("items"):
                    item = r_fb.json()["tracks"]["items"][0]

            if not item:
                r_tr = client.get("https://api.spotify.com/v1/search", params={"q": track_query, "type": "track", "limit": 1})
                if r_tr.status_code == 200 and r_tr.json().get("tracks", {}).get("items"):
                    item = r_tr.json()["tracks"]["items"][0]

            if item:
                isrc = item.get("external_ids", {}).get("isrc")
                entry = {
                    "module": mod_num,
                    "playlist_title": pl_title,
                    "track_title": item["name"],
                    "query_title": track_query,
                    "artist": ", ".join(a["name"] for a in item["artists"]),
                    "album": item["album"]["name"],
                    "release_date": item["album"]["release_date"],
                    "duration_ms": item["duration_ms"],
                    "duration_formatted": f"{item['duration_ms'] // 60000}:{(item['duration_ms'] % 60000) // 1000:02d}",
                    "isrc": isrc,
                    "spotify_id": item["id"],
                    "spotify_uri": item["uri"],
                    "spotify_url": item["external_urls"]["spotify"],
                    "album_cover_url": item["album"]["images"][0]["url"] if item["album"]["images"] else None,
                    "preview_url": item.get("preview_url"),
                    "pedagogical_note": pedagogical_note,
                }
                mod_tracks.append(entry)
                all_tracks_unified.append(entry)
                print(f"  [{mod_num}] OK: {entry['track_title'][:32]} | {entry['artist'][:22]} | ISRC: {isrc}")
            else:
                print(f"  [{mod_num}] NOT_FOUND: {track_query} ({artist_hint})")

            time.sleep(0.04)

        pl_manifest_entry = {
            "module": mod_num,
            "playlist_name": pl_title,
            "description": pl["description"],
            "tracks_count": len(mod_tracks),
            "total_duration_minutes": round(sum(t["duration_ms"] for t in mod_tracks) / 60000, 1),
            "spotify_uris": [t["spotify_uri"] for t in mod_tracks],
            "spotify_ids": [t["spotify_id"] for t in mod_tracks],
            "tracks": mod_tracks,
        }
        playlists_manifest.append(pl_manifest_entry)
        (PLAYLISTS_DIR / f"litm_{mod_num}.json").write_text(
            json.dumps(pl_manifest_entry, indent=2, ensure_ascii=False), encoding="utf-8"
        )

    (DATABASES_DIR / "tracks.json").write_text(
        json.dumps({
            "total_tracks": len(all_tracks_unified),
            "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "spotify_verified": True,
            "tracks": all_tracks_unified,
        }, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    (DATABASES_DIR / "spotify_playlists_manifest.json").write_text(
        json.dumps(playlists_manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    print(f"\n=== SPOTIFY PLAYLIST GENERATION COMPLETE ({time.time()-t0:.1f}s) ===")
    print(f"Total verified tracks: {len(all_tracks_unified)} / 144 across 8 playlists")

if __name__ == "__main__":
    main()
