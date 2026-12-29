# Captions for five unnamed cards, and a question about two portraits by Cornelis de Vos: notes for four museums

**Megachesya**, Independent researcher

Version of 29 December 2026 (first draft 24 December). Not peer-reviewed.

*This work was done by an AI system (Claude, Anthropic) under the author's direction. No specialist has checked it. Corrections are welcome through the issues of https://github.com/Megachesya/museum-portraits*

## Summary

Portrait cards of the nineteenth century were printed in many copies. One copy may have reached a museum without a name and another with a caption. I report five such cases found by comparing images across open collections: three cards in the Rijksmuseum have captioned prints in the Nordiska museet, and two cards in the Museu Frederic Marès have captioned prints in Paris and Girona. One of the three “unknown” sitters in Amsterdam is, according to the Stockholm record, not a person but a costume doll. Separately, I ask a question that I cannot answer: were a portrait of a man in the Louvre and a portrait of a woman offered in 2013, both catalogued as Cornelis de Vos and dated 1632, painted as a pair? All names rest on the records of the other museum. None of the museums has confirmed anything.

## 1. How two cards were compared

The question was never “is this a similar face?” but “is this the same photograph?”. In two prints of one negative every fixed detail (fingers, folds, furniture, backdrop) falls in the same place after one flat mapping of the whole frame. Each image was scaled to a height of 1100 pixels, distinctive points were found automatically (SIFT), and one affine map was fitted (MAGSAC, threshold 4 pixels). The residual shift was also measured in each ninth of the frame: if the camera had moved between two exposures, near and far objects would separate.

As a control, each of the ten images was compared with every image it should not match, 40 pairs in all.

| Unnamed card | Captioned print | Agreeing points | Median residual, px | Largest shift of a zone, px |
|---|---|---|---|---|
| Rijksmuseum RP-F-F20247 | Nordiska NMA.0040218 | 241 | 0.59 | 0.19 |
| Rijksmuseum RP-F-F20248 | Nordiska NMA.0040161 | 184 | 0.72 | 0.30 |
| Rijksmuseum RP-F-F24925 | Nordiska NMA.0042851 | 186 | 0.59 | 0.28 |
| Marès S-21905 | BnF, De Vinck 16665 | 145 | 0.60 | 0.59 |
| Marès S-10588 | Girona 101066 | 1,130 | 0.76 | 1.36 |
| 40 mismatched pairs | | median 4, at most 22 | | |

The control with 22 points compares the two Stockholm cards with each other. The points lie on the printed name of the studio, “W. Eurenius”, below the photographs, and cover 2.6% of the frame. The next largest control has 6.

![**Fig. 1.** RP-F-F20247 (left), NMA.0040218 mapped onto it (centre) and both together, the first in red and the second in cyan (right). Grey and black mean agreement. Rijksmuseum and Nordiska museet, public domain; modified.](../../figures/overlay_RP-F-F20247.jpg 15cm)

## 2. Three cards in Amsterdam

**RP-F-F20247**, “Portrait of an unknown woman in costume, presumably from Rättvik in Sweden”. The print in Stockholm, NMA.0040218, is captioned “Kaj Karin Ersdotter, Boda i Leksand, Dalarna”. Both records name the studio of W. Eurenius.

**RP-F-F20248**, “Portrait of an unknown woman in costume, presumably from Leksand in Sweden”. NMA.0040161 is captioned “Studio portrait of Vass Anna, dressed in folk costume from Rättvik in Dalarna”. The caption speaks of the costume; it does not say that she came from Rättvik.

**RP-F-F24925**, “Portrait of an unknown peasant woman with a rake in Swedish costume”. NMA.0042851 is captioned “Harvest girl from Herrestad in Skåne. Costume doll with a head sculpted by C. A. Söderman, shown at the world exhibition in Paris in 1867”. In the Stockholm print the figure stands on a platform; on the Amsterdam card the platform has been painted over as ground.

The colouring of the cards differs, the photographs do not.

![**Fig. 2.** RP-F-F24925 (left), NMA.0042851 mapped onto it (centre), both together (right). Rijksmuseum and Nordiska museet, public domain; modified.](../../figures/overlay_RP-F-F24925.jpg 15cm)

**A small puzzle.** The handwritten notes on the backs of the Amsterdam cards read “Rattvik” on RP-F-F20247 and “Leksand” on RP-F-F20248. In Stockholm the places are the other way round. The notes may once have been exchanged; I cannot test this.

**A possible second trace.** The register of the Nordiska museet names a Kaj Karin Ersdotter of Boda as the donor of a bodice on 18 April 1884 (NM.0039415). Name and village agree. The museum does not say that she is the sitter, and neither do I. She should not be confused with Märtis Karin Ersdotter, a different and well-known woman from Dalarna.

## 3. Two cards in Barcelona

**S-21905**, “Portrait of a seated lady with a cap”, Disdéri & cie. The same photograph in the Bibliothèque nationale de France, De Vinck 16665, has the printed text “Sa Majesté l’Impératrice Eugénie”. The portrait of the empress itself has long been known; only the name for the Barcelona card is suggested here.

**S-10588**, “Portrait of a lady”. A print in the municipal archive of Girona (101066) is titled “Tia Pepa”, and its description calls her Pepa Carreras. The basis of the name is not stated.

**One image, two records.** The online catalogue of the Museu Frederic Marès shows the same image file, byte for byte, for S-10588 and for S-10580, “Portrait of a lady (Adela)”. The sizes in the records differ (10 × 5.8 and 10.3 × 6.2 cm), so one of the records probably shows the wrong picture. Until this is settled the name “Tia Pepa” belongs to the photograph, not to a particular card. According to the records both cards are on display in room 8, case 2, so a look at the case would decide.

![**Fig. 3.** S-21905 (left), the photograph from De Vinck 16665 mapped onto it (centre), both together (right). Museu Frederic Marès, CC BY-NC 4.0; Bibliothèque nationale de France via Wikimedia Commons; modified.](../../figures/overlay_S-21905.jpg 15cm)

## 4. A question: were two portraits by Cornelis de Vos a pair?

The Louvre holds a portrait of a man aged 45 (RF 2126), attributed to de Vos: the record says the evidence “permits proposing” his name. A portrait of a woman aged 35, also by de Vos, was offered at Sotheby’s New York in 2013 (sale N08952, lot 163). In March 2024 it was on the website of the Jack Kilgore gallery in New York; I do not know where it is now.

| | Man | Woman |
|---|---|---|
| Inscription, upper left | ÆTAˢ 45 1632 | ÆTAˢ 35 1632 (one extra point, digits worn) |
| Panel, cm | 74 × 54 | 73.6 × 53.6 |
| Reverse | Antwerp brand, panel maker’s mark (Gabron’s second punch according to RKD) | Antwerp brand, panel maker’s mark recorded as unknown |
| Turned | towards her | towards him |
| RKDimages | 283605 | 11803 |

![**Fig. 4.** The two panels to scale, as a diagram. The photographs are not reproduced here: that of the woman belongs to Sotheby’s, and the Louvre’s is not free. Both can be seen through the links below.](../../figures/devos_schematic.png 12cm)

The search selected pairs by painter, year, size and stated age, so agreement in these is not independent evidence. Only the form and place of the inscriptions and the turn of the figures were not part of the selection, and mirrored poses are common. Sotheby's catalogue note reports that Katlijne Van der Stighelen, who saw the woman's portrait in 1996 and accepts it as de Vos's work, dates it to about 1630, although it is inscribed 1632. This has to be explained before the two can be called a pair. The Louvre record also says that the man may be Spanish.

Two possible rivals were examined. A *Gentleman* of 1632 in San Francisco (47.15) measures 128 × 98 cm according to a list of 2005, almost twice as large; the link between that entry and the number 47.15 is my inference. A woman from de Vos’s workshop in the Louvre (MI 1009) is 83.5 × 63 cm on an enlarged panel and wears a collar of an earlier fashion.

RKD’s open data record no pendant for either picture.

## 5. Limitations

- I have seen no original and no back of a card or panel, only online images.
- The source of the names in Stockholm and Girona is unknown. “Same photograph” is a strong statement; “this was her name” is only as good as the caption.
- “Adela” and “Tia Pepa” cannot both be right for one image; which card is shown is open.
- Not consulted: the catalogue *Retrat del passat* (Barcelona 2003); K. Van der Stighelen’s monograph on de Vos (1990); the Louvre’s 2009 catalogue of Flemish and Dutch paintings (pp. 290 and 307); the London sale catalogue of 1996. Any of them may already contain part of this.
- For the de Vos pair nothing decisive is known: no names, no coats of arms, no common owner. The same panel maker’s mark on both would strengthen the case; boards from the same tree would settle it.
- Points are counted by a program with particular settings. Other settings give other counts (for S-21905 other crops of the Paris image gave between 32 and 145 points), but the same answer.

## 6. Previous work

I searched by inventory numbers, titles and names on 24 December 2026: for the photographs in English, Spanish and Catalan, with Wikimedia Commons and Europeana; for the paintings in English, Dutch and French, with the Louvre, RKD, Google Books and the Internet Archive. I found no publication that connects these cards or pairs these two portraits. Curators have long known the costume dolls of the 1867 exhibition as such.

## 7. Conclusions

The five photographs are the same in both collections, and the captions can be offered to the museums as additions to their records, with the source stated. The de Vos pair is a question, not a result.

**Data and code.** Images that may be shared, matched points, control results, catalogue records and the program: accompanying package, https://github.com/Megachesya/museum-portraits.

**Records** (opened 24 December 2026)

- Rijksmuseum: https://id.rijksmuseum.nl/200342554, https://id.rijksmuseum.nl/200342555, https://id.rijksmuseum.nl/200334799
- Nordiska museet: https://digitaltmuseum.se/021015706373, https://digitaltmuseum.se/011013842298, https://digitaltmuseum.se/021015706394; bodice: https://kulturarvsdata.se/nomu/object/NM0039415
- Museu Frederic Marès: https://cataleg.museumares.bcn.cat/detall/gabinet_del_colleccionista/H303826 (S-21905), https://cataleg.museumares.bcn.cat/detall/gabinet_del_colleccionista/H301668 (S-10588), https://cataleg.museumares.bcn.cat/detall/gabinet_del_colleccionista/H301651 (S-10580)
- Bibliothèque nationale de France: https://catalogue.bnf.fr/ark:/12148/cb41522800k
- Ajuntament de Girona: https://www.europeana.eu/item/2024914/photography_ProvidedCHO_Ajuntament_de_Girona_101066
- Louvre: https://collections.louvre.fr/ark:/53355/cl010059463
- Sotheby’s: https://www.sothebys.com/en/auctions/ecatalogue/2013/old-master-paintings-n08952/lot.163.html
- Kilgore gallery, archived 30 March 2024: http://web.archive.org/web/20240330224525/https://www.kilgoregallery.com/artworks/categories/3/1061/
- RKD Knowledge Graph (ODC-BY 1.0): https://rkd.triply.cc/rkd/RKD-Knowledge-Graph

**Use of AI.** The image search, the programs, the comparison of records and the draft of this text were made by Claude (Anthropic). Megachesya set the task and is responsible for publication. No separate check of the results by the author or by a specialist is claimed.
