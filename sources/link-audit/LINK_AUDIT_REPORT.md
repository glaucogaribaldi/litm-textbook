# 🔍 Report Forense Completo di Analisi Link e Media — Progetto LITM (Fase 2)

## 1. Sintesi Esecutiva dell'Audit (`@api-guardian` + `@tester`)
- **Fonti analizzate:** Google Doc Master Prompt + Google Doc Indice Corso (`1gDvF3wPVYFlEEdIh80SoMXfwmNTose9JtasnpQGVc68`) + **tutte le 8 Presentazioni Google Slides ufficiali (8/8 = 231 slide + 230 note del relatore)**.
- **Occorrenze totali di link estratte:** **`376`**
- **URL unici distinti sottoposti a verifica multi-livello (HTTP/oEmbed + Browser Chromium reale + MediaWiki API + Archive CDX):** **`182`**
- **Video YouTube unici distinti (`video_id`):** **`60`** → **`60/60` (100%) attivi, visibili, non rimossi e incorporabili (`playableInEmbed: true`)**.
- **Clip audio didattiche su Google Drive (5 file `.wav`):** tutte e 5 verificate e sincronizzate localmente in `assets/audio_demos/` per riproduzione autonoma nel Web Book.

### Distribuzione per Stato di Disponibilità (182 URL unici)
- **`available`**: `166` URL unici
- **`cloudflare_turnstile_protected_with_mirror`**: `7` URL unici
- **`restricted_login_required`**: `6` URL unici
- **`replaced_with_primary_canonical`**: `2` URL unici
- **`decommissioned_replaced_with_archive`**: `1` URL unici

### Top 20 Domini nelle Fonti Didattiche del Corso
- `www.youtube.com`: **74** URL unici
- `www.ableton.com`: **11** URL unici
- `www.thebeatles.com`: **9** URL unici
- `docs.google.com`: **8** URL unici
- `www.loc.gov`: **8** URL unici
- `www.nps.gov`: **6** URL unici
- `drive.google.com`: **5** URL unici
- `www.abbeyroad.com`: **5** URL unici
- `charm.rhul.ac.uk`: **4** URL unici
- `firstsounds.org`: **3** URL unici
- `www.les-paul.com`: **3** URL unici
- `www.shure.com`: **3** URL unici
- `cylinders.library.ucsb.edu`: **2** URL unici
- `help.ableton.com`: **2** URL unici
- `help.antarestech.com`: **2** URL unici
- `sunrecords.com`: **2** URL unici
- `www.neumann.com`: **2** URL unici
- `www.soundonsound.com`: **2** URL unici
- `www.earlymusicsources.com`: **2** URL unici
- `aes.org`: **1** URL unici

---
## 2. Tabella Analitica delle Criticità Rilevate e Risoluzioni Applicate

| # | Modulo / Slide | URL Originale | Diagnosi Tecnica | Azione Correttiva / Sostituzione nel Libro |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Mod 00_COURSE_DOC S.0 | `https://docs.google.com/presentation/d/1wj0je6DdL16GnD1XF-PuqeWQWBikatAsbbPi5oGCCPM/edit?usp=drivesdk` | `restricted_login_required` — INGESTED_OK_BUT_DRIVE_RESTRICTED (Presentazione acquisita; per gli studenti impostare 'Chiunque abbia il link: Visualizzatore') | Sincronizzato in locale nel Web Book; consigliata apertura permessi 'Chiunque abbia il link' su Google Drive |
| 2 | Mod 07 S.24 | `https://drive.google.com/file/d/1-PB3qA8MJ6rDWz-5qhn_f8b4ESzR_Ge0/view?usp=drivesdk` | `restricted_login_required` — SYNCED_LOCALLY_DRIVE_RESTRICTED (File WAV acquisito nel Web Book; su Drive impostare accesso con link per slide) | Sincronizzato in locale nel Web Book; consigliata apertura permessi 'Chiunque abbia il link' su Google Drive |
| 3 | Mod 06 S.14 | `https://drive.google.com/file/d/1GnIOMO_nXZnkZ-Ry01VmdbiCSjkGq3Cq/view?usp=drivesdk` | `restricted_login_required` — SYNCED_LOCALLY_DRIVE_RESTRICTED (File WAV acquisito nel Web Book; su Drive impostare accesso con link per slide) | Sincronizzato in locale nel Web Book; consigliata apertura permessi 'Chiunque abbia il link' su Google Drive |
| 4 | Mod 07 S.17 | `https://drive.google.com/file/d/1WXMgupsxVMUiCm0u-XGf3hBvVvzNZP3f/view?usp=drivesdk` | `restricted_login_required` — SYNCED_LOCALLY_DRIVE_RESTRICTED (File WAV acquisito nel Web Book; su Drive impostare accesso con link per slide) | Sincronizzato in locale nel Web Book; consigliata apertura permessi 'Chiunque abbia il link' su Google Drive |
| 5 | Mod 07 S.14 | `https://drive.google.com/file/d/1lQZvkeVks0mqcjMEEtb5_PVKS8BthikP/view?usp=drivesdk` | `restricted_login_required` — SYNCED_LOCALLY_DRIVE_RESTRICTED (File WAV acquisito nel Web Book; su Drive impostare accesso con link per slide) | Sincronizzato in locale nel Web Book; consigliata apertura permessi 'Chiunque abbia il link' su Google Drive |
| 6 | Mod 07 S.19 | `https://drive.google.com/file/d/1wAQNfD1QA01jAOCSP8CoO9-il_4VjQcV/view?usp=drivesdk` | `restricted_login_required` — SYNCED_LOCALLY_DRIVE_RESTRICTED (File WAV acquisito nel Web Book; su Drive impostare accesso con link per slide) | Sincronizzato in locale nel Web Book; consigliata apertura permessi 'Chiunque abbia il link' su Google Drive |
| 7 | Mod 01 S.21 | `https://music.si.edu/feature/music-and-science` | `decommissioned_replaced_with_archive` — SMITHSONIAN_MICROSITE_OFFLINE -> Sostituito con snapshot Internet Archive verificato (2025-09-15) | https://web.archive.org/web/20250915093105/https://music.si.edu/feature/music-and-science |
| 8 | Mod 07 S.3 | `https://www.capradio.org/news/npr/story?storyid=1186407223` | `replaced_with_primary_canonical` — REPLACED_WITH_CANONICAL_NPR_200_OK (Syndication CapRadio protetta da Cloudflare -> sostituita con articolo originale NPR) | https://www.npr.org/2023/07/11/1186407223/50-years-ago-teenagers-partied-in-the-bronx-and-gave-rise-to-hip-hop |
| 9 | Mod 03 S.15 | `https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/history-of-edison-sound-recordings/history-of-the-edison-disc-phonograph/` | `cloudflare_turnstile_protected_with_mirror` — LIVE_BEHIND_CF_TURNSTILE (Mirror verificato: http://web.archive.org/web/20251207201857/https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/history-of-edison-sound-recordings/history-of-the-edison-disc-phonograph/) | http://web.archive.org/web/20251207201857/https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/history-of-edison-sound-recordings/history-of-the-edison-disc-phonograph/ |
| 10 | Mod 02 S.16 | `https://www.loc.gov/collections/historic-sheet-music/about-this-collection/` | `cloudflare_turnstile_protected_with_mirror` — LIVE_BEHIND_CF_TURNSTILE (Mirror verificato 2026) | https://web.archive.org/web/20260102212338/https://www.loc.gov/collections/historic-sheet-music/about-this-collection |
| 11 | Mod 03 S.22; Mod 03 S.33 | `https://www.loc.gov/collections/national-jukebox/` | `cloudflare_turnstile_protected_with_mirror` — LIVE_BEHIND_CF_TURNSTILE (Mirror verificato: http://web.archive.org/web/20261112025316/https://www.loc.gov/collections/national-jukebox/) | http://web.archive.org/web/20261112025316/https://www.loc.gov/collections/national-jukebox/ |
| 12 | Mod 03 S.9; Mod 03 S.17; Mod 03 S.19 (+2) | `https://www.loc.gov/collections/national-jukebox/articles-and-essays/acoustical-recording/` | `cloudflare_turnstile_protected_with_mirror` — LIVE_BEHIND_CF_TURNSTILE (Mirror verificato: http://web.archive.org/web/20261009112231/https://www.loc.gov/collections/national-jukebox/articles-and-essays/acoustical-recording/) | http://web.archive.org/web/20261009112231/https://www.loc.gov/collections/national-jukebox/articles-and-essays/acoustical-recording/ |
| 13 | Mod 02 S.11 | `https://www.loc.gov/collections/tenth-to-sixteenth-century-liturgical-chants/about-this-collection/` | `cloudflare_turnstile_protected_with_mirror` — LIVE_BEHIND_CF_TURNSTILE (Mirror verificato 2026) | https://web.archive.org/web/20260917063443/https://www.loc.gov/collections/tenth-to-sixteenth-century-liturgical-chants/about-this-collection/ |
| 14 | Mod 02 S.1; Mod 02 S.12 | `https://www.loc.gov/exhibitions/treasures-from-the-library-of-congress/about-this-exhibition/guiding-memory/the-musical-hand/` | `cloudflare_turnstile_protected_with_mirror` — LIVE_BEHIND_CF_TURNSTILE (Mirror verificato 2025) | https://web.archive.org/web/20250616125656/https://www.loc.gov/exhibitions/treasures-from-the-library-of-congress/about-this-exhibition/guiding-memory/the-musical-hand/ |
| 15 | Mod 04 S.13 | `https://www.loc.gov/programs/national-recording-preservation-plan/tools-and-resources/historical-background/timeline/` | `cloudflare_turnstile_protected_with_mirror` — LIVE_BEHIND_CF_TURNSTILE (Mirror verificato: http://web.archive.org/web/20260808233111/https://www.loc.gov/programs/national-recording-preservation-plan/tools-and-resources/historical-background/timeline/) | http://web.archive.org/web/20260808233111/https://www.loc.gov/programs/national-recording-preservation-plan/tools-and-resources/historical-background/timeline/ |
| 16 | Mod 03 S.10 | `https://www.si.edu/object/yt_KRnTFiXkNFw` | `replaced_with_primary_canonical` — REPLACED_WITH_DIRECT_YOUTUBE_NMAH_200_OK (Wrapper si.edu/object/yt_* punta allo stesso video ufficiale Smithsonian già verificato) | https://www.youtube.com/watch?v=KRnTFiXkNFw |

---
## 3. Catalogo Completo dei Video YouTube Verificati per Modulo

- **Modulo 03 (Slide 10)** — **Meet Edison's Tinfoil Phonograph from 1877** · Canale: *National Museum of American History* · ID: `KRnTFiXkNFw` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=KRnTFiXkNFw>
- **Modulo 03 (Slide 20)** — **Making A Record (1918-1924)** · Canale: *British Pathé* · ID: `Pn1r2-t59gA` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=Pn1r2-t59gA>
- **Modulo 03 (Slide 26)** — **Capturing Sound: How Technology Has Changed Music** · Canale: *Library of Congress* · ID: `18Wl6ws9Als` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=18Wl6ws9Als>
- **Modulo 04 (Slide 2)** — **Little Junior's Blue Flames - Mystery Train** · Canale: *Sun Records* · ID: `rsLhbFq7O5g` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=rsLhbFq7O5g>
- **Modulo 04 (Slide 2)** — **Elvis Presley - Mystery Train (Official Audio)** · Canale: *ElvisPresleyVEVO* · ID: `njw2oB8oRTs` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=njw2oB8oRTs>
- **Modulo 04 (Slide 11)** — **Dynamic, Condenser and Ribbon Microphones Explained | Shure** · Canale: *Shure Creators* · ID: `NVbFS8kM2Ms` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=NVbFS8kM2Ms>
- **Modulo 04 (Slide 26)** — **How High the Moon (feat. Mary Ford)** · Canale: *Les Paul - Topic* · ID: `vaAgiEcBMHI` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=vaAgiEcBMHI>
- **Modulo 04 (Slide 32)** — **The Beatles - Tomorrow Never Knows (Take 1 / Audio)** · Canale: *TheBeatlesVEVO* · ID: `qXUm4lAA4ac` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=qXUm4lAA4ac>
- **Modulo 04 (Slide 32)** — **Tomorrow Never Knows (2022 Mix)** · Canale: *The Beatles - Topic* · ID: `O58ouPdjgo0` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=O58ouPdjgo0>
- **Modulo 04 (Slide 35)** — **Rain (Take 5 / Actual Speed)** · Canale: *The Beatles - Topic* · ID: `P3IuNGxGVXk` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=P3IuNGxGVXk>
- **Modulo 04 (Slide 35)** — **Rain (Take 5 / Slowed Down For Master Tape)** · Canale: *The Beatles - Topic* · ID: `RhndH5-aWvY` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=RhndH5-aWvY>
- **Modulo 04 (Slide 36)** — **The Beatles - Rain** · Canale: *TheBeatlesVEVO* · ID: `cK5G8fPmWeA` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=cK5G8fPmWeA>
- **Modulo 04 (Slide 37)** — **The Beatles - Strawberry Fields Forever** · Canale: *TheBeatlesVEVO* · ID: `HtUH9z_Oey8` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=HtUH9z_Oey8>
- **Modulo 04 (Slide 39)** — **The Beatles - The Beatles - A Day In The Life (Official Video)** · Canale: *TheBeatlesVEVO* · ID: `usNsCeOV4GM` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=usNsCeOV4GM>
- **Modulo 06 (Slide 2)** — **The Beatles - Strawberry Fields Forever** · Canale: *TheBeatlesVEVO* · ID: `HtUH9z_Oey8` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=HtUH9z_Oey8>
- **Modulo 06 (Slide 2)** — **Mellotron MkII insides** · Canale: *MrMellotronman* · ID: `N26Um8yA11E` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=N26Um8yA11E>
- **Modulo 06 (Slide 5)** — **Emerson, Lake & Palmer - Lucky Man (Official Audio)** · Canale: *Emerson, Lake and Palmer* · ID: `yRvljAT4O6Q` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=yRvljAT4O6Q>
- **Modulo 06 (Slide 5)** — **EMEAPP: KEITH EMERSON'S MOOG MODULAR SYNTH DEMO** · Canale: *Museum of Music Technology-EMEAPP* · ID: `xeLnOkYWQ_k` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=xeLnOkYWQ_k>
- **Modulo 06 (Slide 7)** — **Pink Floyd - On The Run (2023 Remaster)** · Canale: *Pink Floyd* · ID: `G0wOOlwXLgA` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=G0wOOlwXLgA>
- **Modulo 06 (Slide 7)** — **How to make ON THE RUN on Synthi AKS** · Canale: *inSynthesis* · ID: `u4Hz_srWWVg` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=u4Hz_srWWVg>
- **Modulo 06 (Slide 9)** — **Shine On You Crazy Diamond (Pts. 1-5)** · Canale: *PINK FLOYD - Topic* · ID: `Tu7oq3VNgpY` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=Tu7oq3VNgpY>
- **Modulo 06 (Slide 9)** — **The 2014 BMF Minimoog Raffle:  The Minimoog Filter!** · Canale: *moogfoundation* · ID: `yPHJA092a9w` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=yPHJA092a9w>
- **Modulo 06 (Slide 11)** — **I Feel Love** · Canale: *Donna Summer - Topic* · ID: `nTNcCKq6V2c` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=nTNcCKq6V2c>
- **Modulo 06 (Slide 11)** — **Giorgio Moroder - From Here To Eternity [Remastered] (HD)** · Canale: *OasisRecords1975* · ID: `qTFEyFEu1Fk` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=qTFEyFEu1Fk>
- **Modulo 06 (Slide 17)** — **Yamaha DX7 - the 32 classic factory patches** · Canale: *SynthMania* · ID: `F3rrjQtQe5A` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=F3rrjQtQe5A>
- **Modulo 06 (Slide 19)** — **Yamaha DX7 - Classic EPiano** · Canale: *Hard Sync* · ID: `FJppOndaD0I` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=FJppOndaD0I>
- **Modulo 06 (Slide 20)** — **The Alan Parsons Project - Sirius (Official Audio)** · Canale: *AlanParsonsVEVO* · ID: `OkC_oi0ksuw` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=OkC_oi0ksuw>
- **Modulo 06 (Slide 20)** — **The Alan Parsons Project - Eye in the Sky (Official Audio)** · Canale: *AlanParsonsVEVO* · ID: `56hqrlQxMMI` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=56hqrlQxMMI>
- **Modulo 07 (Slide 4)** — **Funky Drummer** · Canale: *James Brown - Topic* · ID: `t5C1lqBR8uw` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=t5C1lqBR8uw>
- **Modulo 07 (Slide 4)** — **Incredible Bongo Band – Apache** · Canale: *Mr Bongo* · ID: `WY-Z6wm6TMQ` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=WY-Z6wm6TMQ>
- **Modulo 07 (Slide 5)** — **🔥 Grandmaster Flash demonstrates the “Quick Mix Theory”! | DRINK CHAMPS** · Canale: *Drink Champs* · ID: `OgSZM3SQj1I` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=OgSZM3SQj1I>
- **Modulo 07 (Slide 7)** — **The Adventures of Grandmaster Flash on the Wheels of Steel** · Canale: *Grandmaster Flash - Topic* · ID: `JArJLBBEDVk` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=JArJLBBEDVk>
- **Modulo 07 (Slide 14)** — **Ableton Sampling Tutorial in Simpler – Slicing Samples** · Canale: *Ableton* · ID: `o-mGmyW6-HY` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=o-mGmyW6-HY>
- **Modulo 07 (Slide 20)** — **Getting Started with MPC One | Sampling & Chops** · Canale: *Akai Professional* · ID: `ifgHmPq-4pI` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=ifgHmPq-4pI>
- **Modulo 07 (Slide 21)** — **How to use the E-mu SP1200 Tutorial** · Canale: *TONELAB* · ID: `w7EXV9bGDGI` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=w7EXV9bGDGI>
- **Modulo 07 (Slide 25)** — **So Wassup? Episode 4 | Gang Starr "Mass Appeal"** · Canale: *DJ Premier* · ID: `YfmPSZDuNp8` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=YfmPSZDuNp8>
- **Modulo 07 (Slide 25)** — **Mass Appeal** · Canale: *Gang Starr - Topic* · ID: `mEgTtsHUnrQ` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=mEgTtsHUnrQ>
- **Modulo 07 (Slide 26)** — **I Can't Stand (To See You Cry)** · Canale: *The Escorts - Topic* · ID: `U9hJZLQr2_E` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=U9hJZLQr2_E>
- **Modulo 07 (Slide 26)** — **J Dilla - Don't Cry** · Canale: *Stones Throw* · ID: `NHn-G_YpQB0` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=NHn-G_YpQB0>
- **Modulo 07 (Slide 29)** — **Public Enemy - Fight The Power (Official Music Video)** · Canale: *PublicEnemyVEVO* · ID: `mmo3HFa2vjg` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=mmo3HFa2vjg>
- **Modulo 07 (Slide 29)** — **Public Enemy - Fight The Power (2020 Remix) feat. Nas, Rapsody, Black Thought, Jahi, YG & QuestLove** · Canale: *Channel ZERO* · ID: `nNUl8bAKdi4` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=nNUl8bAKdi4>
- **Modulo 07 (Slide 30)** — **Danger Mouse - 99 Problems** · Canale: *J Scar* · ID: `DtfEYuZhDjo` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=DtfEYuZhDjo>
- **Modulo 07 (Slide 32)** — **Good Times** · Canale: *Chic - Topic* · ID: `c3Hqy88oLIg` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=c3Hqy88oLIg>
- **Modulo 07 (Slide 32)** — **The Sugarhill Gang - Rapper's Delight (Official Animated Video)** · Canale: *Sugarhill Records* · ID: `H8yUxDOHlh8` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=H8yUxDOHlh8>
- **Modulo 07 (Slide 32)** — **Nile Rodgers Discusses Legendary Bassline of "Good Times," Sampling & FOLD! Festival** · Canale: *SWAY'S UNIVERSE* · ID: `UkjJx6rYrOo` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=UkjJx6rYrOo>
- **Modulo 07 (Slide 36)** — **Lou Reed - Walk on the Wild Side (Official Audio)** · Canale: *LouReedVEVO* · ID: `oG6fayQBm9w` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=oG6fayQBm9w>
- **Modulo 07 (Slide 36)** — **A Tribe Called Quest - Can I Kick It? (Official Audio)** · Canale: *TribeCalledQuestVEVO* · ID: `D-uV8TGjaGU` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=D-uV8TGjaGU>
- **Modulo 08 (Slide 2)** — **Billie Eilish - bad guy** · Canale: *BillieEilishVEVO* · ID: `DyDfgMOUjCI` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=DyDfgMOUjCI>
- **Modulo 08 (Slide 2)** — **Billie Eilish and Finneas Break Down Her Hit Song 'Bad Guy'** · Canale: *Rolling Stone* · ID: `kpx2-EMfdbg` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=kpx2-EMfdbg>
- **Modulo 08 (Slide 5)** — **Steinberg Cubase with atari in the 90th | Ragtime Technology** · Canale: *Ragtime* · ID: `Q4pe2UR2t4Y` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=Q4pe2UR2t4Y>
- **Modulo 08 (Slide 7)** — **Hi-Tech Recording Studio (1993) | Early Pro Tools Demo, Digital Recording & Live Performance** · Canale: *The Spot Studio* · ID: `4EUPmcRipio` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=4EUPmcRipio>
- **Modulo 08 (Slide 9)** — **Fatboy Slim - The Rockafeller Skank** · Canale: *FatboySlimVEVO* · ID: `nmsTwQb1csc` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=nmsTwQb1csc>
- **Modulo 08 (Slide 9)** — **Fatboy Slim - The Rockafeller Skank | Het verhaal achter het nummer** · Canale: *Top 2000 a gogo* · ID: `qLjgXPDzeZo` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=qLjgXPDzeZo>
- **Modulo 08 (Slide 19)** — **Learn Live: Comping** · Canale: *Ableton* · ID: `uSzDKw-GFIU` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=uSzDKw-GFIU>
- **Modulo 08 (Slide 22)** — **Learn Live: Session View** · Canale: *Ableton* · ID: `qv_N3plJYx4` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=qv_N3plJYx4>
- **Modulo 08 (Slide 27)** — **Learn Live: Sidechaining audio** · Canale: *Ableton* · ID: `rbuTKgcteKo` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=rbuTKgcteKo>
- **Modulo 08 (Slide 32)** — **Learn Live: Exporting** · Canale: *Ableton* · ID: `JTtSihQ8QX0` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=JTtSihQ8QX0>
- **Modulo 08 (Slide 33)** — **Cher - Believe (Official Music Video) [4K Remaster]** · Canale: *Cher* · ID: `nZXRV4MezEw` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=nZXRV4MezEw>
- **Modulo 08 (Slide 36)** — **Introducing AutoTune Advanced: A Complete Tutorial** · Canale: *AutoTune* · ID: `8aTxQgEKRb0` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=8aTxQgEKRb0>
- **Modulo 08 (Slide 37)** — **T-Pain - Buy U A Drank (Shawty Snappin') (Official HD Video) ft. Yung Joc** · Canale: *TPainVEVO* · ID: `dBrRBZy8OTs` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=dBrRBZy8OTs>
- **Modulo 08 (Slide 37)** — **T-Pain: NPR Music Tiny Desk Concert** · Canale: *NPR Music* · ID: `CIjXUg1s5gc` · Stato: `✅ 200 OK + Embeddable` — <https://www.youtube.com/watch?v=CIjXUg1s5gc>