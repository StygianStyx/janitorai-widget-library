"""Real, verified example audio (public domain / CC0 / CC BY) shared by every generator.
All URLs were checked: HTTP 200, content-type audio/mpeg. Credits live in README.md (Music credits).
None of these are anyone's personal songs or covers."""
CB = "https://files.catbox.moe/"
TRACKS = [
    # title, composer, performer + licence, mm:ss, url
    dict(title="Toccata and Fugue in D minor", short="Toccata &amp; Fugue", composer="Bach", perf="Ashtar Moïra, organ (public domain)", dur="8:34", url=CB + "18oxaz.mp3"),
    dict(title="Clair de Lune", short="Clair de Lune", composer="Debussy", perf="Laurens Goedhart, piano (CC BY)", dur="5:04", url=CB + "di3lqr.mp3"),
    dict(title="Moonlight Sonata, I. Adagio sostenuto", short="Moonlight Sonata", composer="Beethoven", perf="Paul Pitman for Musopen (public domain)", dur="5:36", url=CB + "sln6e1.mp3"),
    dict(title="Gymnopédie No. 1", short="Gymnopédie No. 1", composer="Satie", perf="Robin Alciatore for Musopen (public domain)", dur="3:04", url=CB + "wdsmu5.mp3"),
    dict(title="Funeral March, Sonata No. 2", short="Funeral March", composer="Chopin", perf="Paul Pitman for Musopen (public domain)", dur="9:12", url=CB + "jldss2.mp3"),
    dict(title="In the Hall of the Mountain King", short="Mountain King", composer="Grieg", perf="Czech National Symphony Orchestra for Musopen (public domain)", dur="2:34", url=CB + "ixk25a.mp3"),
    dict(title="Cello Suite No. 1, Prelude", short="Cello Suite No. 1", composer="Bach", perf="Chris, cello (CC0)", dur="2:35", url=CB + "m6jhw7.mp3"),
    dict(title="Nocturne Op. 9 No. 2", short="Nocturne Op. 9 No. 2", composer="Chopin", perf="Peter Johnston for Musopen (CC0)", dur="4:19", url=CB + "vl487f.mp3"),
    dict(title="Prelude Op. 28 No. 4", short="Prelude Op. 28 No. 4", composer="Chopin", perf="Ivan Ilić, piano (CC BY 3.0)", dur="1:50", url=CB + "46jftd.mp3"),
    dict(title="Für Elise", short="Für Elise", composer="Beethoven", perf="V. Gao, piano (public domain)", dur="2:57", url=CB + "3e09ub.mp3"),
    dict(title="Winter, I. Allegro non molto", short="Vivaldi: Winter", composer="Vivaldi", perf="U.S. Air Force Concert Band (US government work)", dur="3:18", url=CB + "gnkg9k.mp3"),
]
def url(n): return TRACKS[(n - 1) % len(TRACKS)]["url"]
def tr(n): return TRACKS[(n - 1) % len(TRACKS)]
