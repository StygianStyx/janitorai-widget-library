#!/usr/bin/env python3
"""One-time builder for widgets/14-phone-plus-casting-frame: takes the linked Phone + Aura frame base
(tools/generators/phone_cast_base.html) and fills it with Persephone's Underworld Anthology copy and real PD/CC audio."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from tracks import TRACKS
ROOT = Path(__file__).resolve().parents[2]
s = (Path(__file__).resolve().parent / "phone_cast_base.html").read_text(encoding="utf-8")
OLD_T = ["Pomegranate Seeds", "Asphodel Meadows", "The Dread Queen", "Gold Beneath the Earth", "River of Silver", "Six Months of Spring", "Narcissus at Dusk", "Lantern in the Vault", "Obsidian Waltz", "The Sovereign Returns", "Garnet Hymn", "When the Meadow Wakes"]
OLD_D = ["3:12", "2:48", "4:05", "3:30", "2:56", "3:44", "3:08", "2:39", "4:12", "3:27", "2:51", "3:36"]
for i in range(12):
    k = TRACKS[i % len(TRACKS)]
    s = s.replace("https://example.com/your-audio-%02d.mp3" % (i + 1), k["url"])
    s = s.replace(f">{OLD_T[i]}<", f">{k['short']}<")
    s = s.replace(f"Example Artist &#183; {OLD_D[i]}", f"{k['composer']} &#183; {k['dur']}")
s = s.replace(">Example Artist<", ">" + TRACKS[0]["composer"] + "<")
R = [
 ("Your one-line listing hook goes here.", "Tap a photo in her phone: it opens full screen and casts to the Aura frame below."),
 ("Subtitle &#183; time &#183; place", "Equinox eve &#183; 11:14 PM &#183; Asphodel"),
 ("Opener 1 title", "The Equinox Feast"),
 ("Opener 2 title", "Charon Waves You Aboard"),
 ("Opener 3 title", "A Seat by the Hearth"),
 ("Opener 4 title", "Lantern Walk at the Crossroads"),
 ("Opener 5 title", "The Vault of Plouton"),
 ("Opener 6 title", "Rites on the Vine Terrace"),
 ("Opener 7 title", "Isles of the Blessed"),
 ("Opener 8 title", "The Meadow of Enna"),
 ("Opener 9 title", "Oath on the Styx"),
 ("Character&#39;s Phone", "Persephone&#39;s Phone + Aura Frame"),
 ("an example tagline in italics.", "the Dread Queen, casting to the bedside frame."),
 ("Widget text &#183; date &#183; place", "Equinox eve &#183; Asphodel Meadows"),
 ("Your character&#39;s lock-screen line.", "Six seeds. My choice. Always mine."),
 ("Example notification text goes here.", "Styx: do you remember the Meadow of Enna?"),
 ("Example event reminder goes here.", "Fri: Ambrosia in bed with Hades."),
 ("Example note preview goes here.", "Enter with invitation, leave with permission."),
 ("Example frame idle text", "The Unseen &#183; Spring"),
 ("Cast from the phone &#183; Example slot", "Cast from Persephone&#39;s phone"),
 (">One<", ">Styx<"), (">Two<", ">Hades<"), (">Three<", ">Melino&euml;<"),
 ("Contact one &#183; 9:12 PM", "Styx &#183; 2:14 AM"),
 ("Incoming message example. Swap in your own text.", "do you remember the Meadow of Enna? the narcissus by the water"),
 ("Outgoing reply example.", "Everyone tells it like a theft. I walked to the edge and looked down first."),
 ("Another incoming line.", "I carried the oath. By my black water: you chose."),
 ("Contact two &#183; yesterday", "Hades &#183; 9:12 PM"),
 ("Example thread number two.", "Your basalt seat is dusted. The Great Hall is lit."),
 ("Reply goes here.", "Ask first, as always."),
 ("Contact three &#183; Monday", "Melino&euml; &#183; Monday"),
 ("Example thread number three.", "Yet madness may also be mercy when the body&#39;s debt is too cruel. I stayed with the dying at Troy."),
 ("Short reply.", "Keep the lantern lit, little twilight."),
 ("An unsent draft your character never sent.", "Mother, the equinox is a treaty, not a sentence. I rule here."),
 ("Note title", "six seeds"), ("A handwritten-feeling note. Replace with a letter, a list, or a secret your character keeps.", "Six seeds was never a trap. It was a choice, and the choice was mine."),
 ("Second note", "xenia (house law)"), ("Plain note text. Notes scroll inside the locked screen, so long text never stretches the phone.", "Enter with invitation. Leave with permission. Respect the house&#39;s boundaries."),
 ("Third note", "errands"), ("A short list: item one &#183; item two &#183; item three.", "wheat thread for Cronus &#183; obols for Plouton&#39;s fountain &#183; three honey cakes for Cerberus"),
 ("Example playlist &#183; 12 songs, 40+ min", "Songs for the Long Night &#183; public-domain classics"),
 ("Credit your artists and licenses here. Every audio URL is a placeholder: replace https://example.com/your-audio-NN.mp3.", "Public-domain / CC example tracks (credits in the repo README). Swap each src for your own mp3."),
 ("Example event. The meadow wakes.", "Despoina ascends at dawn."), ("Event two", "Ambrosia in bed with Hades"), ("Example description.", "do not disturb. tell Thanatos."),
 ("Event three", "Lantern walk with Melino&euml;"), ("Example event. The return below.", "The Queen returns to her older seat."),
 ("Pinned: an example social or group-chat feed.", "Pinned: the household chat."),
 ("Account one", "Dionysus"), ("Example post text.", "rebirth rites at the vine terrace tonight, bring the mysteries"),
 ("Account two", "Hecate"), ("Example reply text.", "torches lit at the crossroads"),
 ("Example post by the phone&#39;s owner.", "Friday is taken. Do not ask what for."),
 ("Example banking or inventory app.", "Plouton&#39;s ledger: silver for the penniless righteous."),
 ("Income example", "Fountain of obols"), ("Expense example", "Charon&#39;s fares, covered"), ("Item example", "Garnets of the east vault"), ("Example line", "the Rich One provides"),
 ("Counter example", "Seasons"), ("Use this app for a streak, countdown, or mood tracker.", "Six months above, six below. Sovereign in both."),
 ("Character Name", "Persephone (Despoina)"), ("Short one-line descriptor.", "Dread Queen, co-ruler of the Underworld."),
 ("Example place", "Hall of Hades"), ("Where the story is set.", "beneath the earth, where the five rivers meet."),
 ("Who they are to {{user}}.", "Your host. Xenia applies."), ("Example location.", "The Underworld &amp; the Meadow of Enna."),
 ("Two or three sentences that set up the scene. Keep spoilers in the private definition.", "The co-rulers keep an open house on equinox eve. You are a guest. Enter with invitation."),
 ("How they talk.", "Warm, regal, unhurried. Never asks twice."),
 ("&#8220;An example quote.&#8221;", "&#8220;Six seeds. My choice.&#8221;"), ("&#8220;A second example quote.&#8221;", "&#8220;Darkness is a hearth, not a sin.&#8221;"),
 ("example &#183; example &#183; example", "abduction myths &#183; being called a victim &#183; Zeus&#39;s gossip"),
 ("The player chooses when, where and who they are.", "You choose when, where and who you are."),
 ("Tag &#183; Tag &#183; Tag &#183; Tag", "Underworld &#183; Chthonic myth &#183; Sovereign couple &#183; Xenia"),
 ("List keyword-triggered lorebook entries here.", "Lorebook triggers: Melino&euml;, Dionysus, Cronus, Plouton, Styx, Cerberus."),
]
for a, b in R: s = s.replace(a, b)
out = ROOT / "widgets" / "14-phone-plus-casting-frame" / "phone-casting-frame.html"
out.parent.mkdir(parents=True, exist_ok=True); out.write_text(s, encoding="utf-8")
print(out, len(s), "example.com left:", s.count("example.com"))
