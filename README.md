# Captions for five unnamed museum cards, and a question about two portraits by Cornelis de Vos

> **Read this first.** This work was done by an AI system (Claude, Anthropic) under the direction of the owner of this repository (Megachesya, independent researcher). No specialist has checked it. Corrections and pointers to earlier work are welcome: please open an [issue](https://github.com/Megachesya/museum-portraits/issues).

**Claim.** Three photograph cards whose sitters are “unknown” in the Rijksmuseum are prints of photographs that have captions in the Nordiska museet, Stockholm; one of the “sitters” is a costume doll. Two unnamed ladies in the Museu Frederic Marès, Barcelona, are the same photographs as captioned prints in Paris (the Empress Eugénie) and Girona (“Tia Pepa”). The names and the costume doll have long been public in the other collections; what is offered here is only the link between the records.

**A question, not a finding.** Were Louvre RF 2126 and a portrait offered at Sotheby's in 2013, both catalogued as works of Cornelis de Vos and dated 1632, painted as a pair? Our search picked them by painter, year, panel size and stated age, so agreement in these is not independent evidence. Sotheby's catalogue note also reports that Katlijne Van der Stighelen, who wrote the monograph on de Vos's portraits (1990), dates the woman's portrait to about 1630, although it is inscribed 1632. We have not consulted her book; if the pairing has been discussed, it may be there.

Status on 29 December 2026: released here; not confirmed by any museum. Searches of 24 December 2026 found no publication that links these records; the gaps are listed below.

## Check it in five minutes

Open `figures/overlay_RP-F-F20247.jpg`: left the Amsterdam card, centre the Stockholm print mapped onto it, right both together in red and cyan. Then open the two records linked in `data/objects.csv`.

## Folders

| Folder | Content |
|---|---|
| `article/` | note in English (.docx, .pdf), Russian translation |
| `data/` | table of objects, image files that may be shared, matched points, controls, saved catalogue records; see `data/README.md` |
| `code/` | the comparison program and its expected output |
| `figures/` | overlays of the five pairs, diagram of the two panels, `CREDITS.csv` |
| `documents/` | `sources.csv`: every record used, with links and dates |
| `verification/` | report of an independent check |

## Repeat it

Python 3.12 or later, about one minute: `bash code/run_all.sh`. The output should agree with `code/expected_output.txt`. Any two images: `python match_images.py a.jpg b.jpg`.

## How sure are we?

- *Same photograph* (all five pairs): very sure. 145 to 1,130 agreeing points with a median residual below one pixel at a height of 1100; 40 mismatched pairs give a median of 4.
- *The names*: as reliable as the captions of the other museum. We do not know where these come from.
- *“Tia Pepa”*: the Barcelona site shows the same image file for two cards, S-10588 and S-10580 (“Adela”). Which card it shows is open.
- *De Vos*: unknown. It is an open question; nothing decisive is known.

## Against it, and not checked

No original and no reverse was seen. The search selected the de Vos portraits by year, size and stated age, so agreement in these proves little. Not consulted: *Retrat del passat* (Barcelona 2003), Van der Stighelen (1990), the Louvre catalogue of 2009, the London sale of 1996. We found no earlier publication, which does not mean that there is none.

## Pictures that are not here

No photograph of either de Vos portrait is included: those of Sotheby's, the Louvre and RKD are not published here. The repository has links and our own diagram instead.

## Citation and licence

See `CITATION.cff` and `LICENSE.md`. The images from the Museu Frederic Marès are CC BY-NC 4.0: no commercial use. The image De Vinck 16665 is credited to gallica.bnf.fr / Bibliothèque nationale de France, which sets its own terms for commercial reuse. Text, search and programs were made by Claude (Anthropic); Megachesya set the task and is responsible for publication. Questions and corrections: issues of this repository.
