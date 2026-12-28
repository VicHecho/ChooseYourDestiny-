# Earthy Provisions · Hashish · full series (long-form YouTube) · for Mon Dec 28, 2026
BUILT Dec 28, 12:30 PM ET: renders branch earthy-provisions/longform/hashish/earthy-provisions-hashish-full-20261228.mp4 (11:53, 1920×1080, 43 MB)
at renders commit c8656dfd822e1bb63515165f573f962b7cc292c6. Cuts (s): 102.28 · 87.69 · 107.44 · 86.13 · 104.70 · 95.67 · 93.94 (Ep 7 set by hand:
its "That's hashish..." line doesn't match Ep 1's audio, 0.21; the cut sits in the pause before the wallpaper line, like the others).
Chapters below drop the 6 s intro and 9 s outro marks (YouTube needs each chapter to run 10 s or more); the full list is in the -chapters.txt.
In Files 3–6 the HASHISH bump card comes in about 3 s late in the episode renders (the known scene-timing issue), so it falls after the cut.
Build: tools/earthy-gen/hashish_longform_20261220.py (16:9, 1920×1080). Runs after Ep 7 renders on Dec 28 (Choosebot: by 11 AM ET).
  python3 tools/earthy-gen/hashish_longform_20261220.py <src> <work> earthy-provisions-hashish-full-20261228.mp4 1,2,3,4,5,6,7
  <src> = the 7 episode finals + voice wavs from the renders branch (earthy-provisions/2026-12-2x-epN-hashish/final/,
  named earthy-provisions-hashish-epN-final-<date>.mp4 / -voice-<date>.wav; the tool finds them as they are).
  PREP=1 builds the clips of whatever is already rendered and skips the join (any day after Ep 1); then on Dec 28
  REUSE=1 joins all seven. Output goes to the renders branch at earthy-provisions/longform/hashish/ (mp4, -thumb.jpg, -chapters.txt).
Each episode is cut right after "Hashish. One of the Earth's provisions." ("That's hashish. ..." in Ep 7), so the
wallpaper plug, "Next time" and end screen don't repeat. The tool cuts that line out of Ep 1's voice and checks it
against the other episodes before using it (tested on the six Holly voices Dec 20: same cuts as the Holly build, within 0.01 s).
If a match is low it stops and asks for CUTS="7:123.4" (video seconds). Ep 2's dogbane warning sits before the cut, so it stays in.
Win95 chapter card between files, live chapter list on the right, intro and outro cards, loudness -14 LUFS.

## Schedule (Vic said yes, Dec 20: "Go for all")
Mon Dec 28, 3:50 PM ET, same slot as the Holly full video. A follow-up in the Hack The Matrix thread 2 chat
(Dec 28, 12:13 PM ET) builds it once Ep 7 has rendered, pushes it to the renders branch and books it in Metricool. Ep 7 airs at 12:30 PM the same day.
YouTube only, regular video (16:9, not a Short).

## Title (99 characters)
Hashish: Randolph's Royal Road, Scythians & the Hashish Eaters · Earthy Provisions (All 7 Episodes)

## Description
One plant, seven files. The full hashish series from Earthy Provisions: Paschal Beverly Randolph, the free man of color who credited hashish with his "royal road" to the spirit world; why hemp and cannabis are one species, and the two plants America called "Indian hemp"; Scythian vapor tents, the frozen tombs of Pazyryk and the legend of the Assassins; diamba's road from Angola to Rio's 1830 pipe law; Saturn's plant in the old herbals and the hemp charms of modern magic; O'Shaughnessy's trials, the hashish eaters' club in Paris and an American who wrote it all down; and Toledo, 1875: a newspaper, a court record and a legend about how Randolph died.

History and lore only, every use credited to the people and records that kept it. Not advice to use any drug; cannabis laws differ from place to place. Dogbane, the other "Indian hemp," is poisonous to people and animals.

Chapters:
0:00 1 · The Royal Road
1:51 2 · Meet the Plant
3:22 3 · The Old World
5:12 4 · Angola to Rio
6:41 5 · The Planets
8:29 6 · The Hashish Eaters
10:08 7 · Toledo, 1875

New Earthy Provisions daily, plus The Zodiac, THE SKY and Hack The Matrix: https://chooseyourdestiny.us

Sources: Deveney, Paschal Beverly Randolph (SUNY, 1996) · Hanegraaff, "The First Psychonaut?" IJSNR 7.2 (2016) · Banner of Light (1860) · Godwin, Chanel & Deveney, The Hermetic Brotherhood of Luxor (1995) · Waite, The Brotherhood of the Rosy Cross (1924) · Toledo Daily Blade, "By His Own Hand" (July 29, 1875) · Lucas County Probate Court death records · O'Shaughnessy, On the Preparations of the Indian Hemp, or Gunjah (Calcutta, 1839) · Moreau, Du Hachisch et de l'aliénation mentale (1845) · Gautier, "Le Club des Hachichins," Revue des Deux Mondes (1846) · Baudelaire, Les Paradis artificiels (1860) · Ludlow, The Hasheesh Eater (1857) · USP (1850) · USDA NRCS Plant Guide: Indian Hemp (Apocynum cannabinum) · Moerman, Native American Medicinal Plants (2009) · Duvall, "Drugs, Labor, and Knowledge in Western Central Africa," AHA 2016 · Souza, Sonhos da diamba (EDUFBA, 2015) · Câmara Municipal do Rio de Janeiro, postura of Oct 4, 1830 · SlaveVoyages (Trans-Atlantic Slave Trade Database) · Hopkins, A History of the Hemp Industry in Kentucky (1951) · Herodotus, Histories 4.73–75 (tr. Godley, 1920) · Rudenko, Frozen Tombs of Siberia (1953; Eng. 1970) · Manniche, An Ancient Egyptian Herbal (1989) · Daftary, The Assassin Legends (1994) · Marco Polo, The Travels · Culpeper, The English Physitian (1652) · Cunningham, Encyclopedia of Magical Herbs (1985) · the Bhagavata Purana · Art after O. W. Thomé, Flora von Deutschland (1885) and F. E. Köhler, Medizinal-Pflanzen (1887)

#earthyprovisions #pbrandolph #hemp #occulthistory #history #folklore

## Settings
Type: regular video (16:9) · Audience: not made for kids · Category: Education · Altered content: No
Thumbnail: earthy-provisions-hashish-full-20261228-thumb.jpg (1280×720, from the intro card)
After it's live: pin a comment pointing to the playlist of single episodes (by hand).
