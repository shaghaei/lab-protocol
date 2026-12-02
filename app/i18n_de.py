"""German texts. The English text is the key; placeholders in {braces} stay as they are.

Terms used throughout: Kurs (course and class), Kursleitung (teacher),
Arbeitsplatz (lab station), Messung (run), Hinweise (findings).
"""
DE = {
    # navigation, frame ---------------------------------------------------------
    "Main": "Hauptmenü",
    "Experiments": "Versuche",
    "Courses": "Kurse",
    "Create experiment": "Versuch erstellen",
    "About": "Über",
    "Language": "Sprache",
    "Software demo with synthetic data. Not an official lab instruction: carry out experiments only under supervision and follow the safety data sheets.":
        "Software-Demo mit synthetischen Daten. Keine offizielle Versuchsanleitung: Versuche nur unter Aufsicht und nach den Sicherheitsdatenblättern durchführen.",
    "The app gives feedback and never grades.": "Die App gibt Rückmeldung und bewertet nie.",
    "How it works and privacy": "Funktionsweise und Datenschutz",

    # catalog -------------------------------------------------------------------
    "Lab protocols, checked at the bench": "Laborprotokolle, direkt am Platz geprüft",
    "Pick your experiment, enter your measurements once and see right away where you stand in the class, with tips if something looks off.":
        "Versuch wählen, Messwerte einmal eintragen und sofort sehen, wo Sie im Kurs stehen – mit Hinweisen, falls etwas auffällt.",
    "experiments": "Versuche",
    "group results": "Gruppenergebnisse",
    "Filter by category": "Nach Kategorie filtern",
    "All": "Alle",
    "Expected result": "Erwartetes Ergebnis",
    "custom": "eigener",
    "custom experiment": "eigener Versuch",
    "<b>{n}</b> run per group": "<b>{n}</b> Messung pro Gruppe",
    "<b>{n}</b> runs per group": "<b>{n}</b> Messungen pro Gruppe",
    "<b>{n}</b> group": "<b>{n}</b> Gruppe",
    "<b>{n}</b> groups": "<b>{n}</b> Gruppen",
    "Create your own experiment": "Eigenen Versuch erstellen",
    "Start from a template or from scratch.": "Mit einer Vorlage oder ganz neu beginnen.",

    # categories and builder templates --------------------------------------------
    "Titration": "Titration",
    "Gravimetry": "Gravimetrie",
    "Calibration": "Kalibrierung",
    "Gas laws": "Gasgesetze",
    "Other": "Sonstiges",
    "Titration: content of a sample": "Titration: Gehalt einer Probe",
    "Titration: factor of a solution": "Titration: Faktor einer Maßlösung",
    "Gravimetry: mass difference": "Gravimetrie: Massendifferenz",
    "Calibration by weighing": "Kalibrierung durch Wägung",
    "Gas volume": "Gasvolumen",

    # experiment pages ------------------------------------------------------------
    "Step {n}": "Schritt {n}",
    "Experiment": "Versuch",
    "Course": "Kursübersicht",
    "Overview": "Überblick",
    "Enter values": "Werte eintragen",
    "Class": "Alle Gruppen",
    "Stations": "Arbeitsplätze",
    "Experiment saved. Share this page with your groups, or enter the first values yourself.":
        "Versuch gespeichert. Teilen Sie diese Seite mit Ihren Gruppen oder tragen Sie die ersten Werte selbst ein.",
    "Procedure": "Durchführung",
    "Calculation": "Berechnung",
    "Symbol": "Symbol",
    "Measured quantity": "Messgröße",
    "Unit": "Einheit",
    "Range": "Bereich",
    "Decimals": "Nachkommastellen",
    "{lo} to {hi}": "{lo} bis {hi}",
    "constant {value}": "Konstante {value}",
    "Sources": "Quellen",
    "This course": "Dieser Kurs",
    "Groups": "Gruppen",
    "With findings": "Mit Hinweisen",
    "Class median": "Kursmedian",
    "Expected": "Erwartet",
    "Usual range": "Üblicher Bereich",
    "Runs per group": "Messungen pro Gruppe",
    "Lab stations": "Arbeitsplätze",
    "See the class": "Alle Gruppen ansehen",
    "Adapt it": "Anpassen",
    "Make your own version with other quantities, more runs or a different formula.":
        "Eine eigene Fassung mit anderen Messgrößen, mehr Messungen oder einer anderen Formel erstellen.",
    "Copy and edit": "Kopieren und bearbeiten",
    "Delete this experiment and all its results?": "Diesen Versuch und alle Ergebnisse löschen?",
    "Delete experiment": "Versuch löschen",

    # entry -----------------------------------------------------------------------
    "Copy the values exactly as they stand in your lab journal. Submitting locks them, then you see your result next to the class.":
        "Übertragen Sie die Werte genau so, wie sie im Laborjournal stehen. Nach dem Absenden sind sie gesperrt, und Sie sehen Ihr Ergebnis im Vergleich zum Kurs.",
    "These values need a second look:": "Diese Werte bitte noch einmal prüfen:",
    "Your group": "Ihre Gruppe",
    "Group": "Gruppe",
    "Choose": "Auswählen",
    "Only groups of this step that have not submitted yet.": "Nur Gruppen dieses Schritts, die noch nichts abgegeben haben.",
    "All groups of this step have submitted.": "Alle Gruppen dieses Schritts haben abgegeben.",
    "Group code": "Gruppenkennung",
    "From the course list. No names.": "Aus der Kursliste. Keine Namen.",
    "Lab station": "Arbeitsplatz",
    "Station {n}": "Platz {n}",
    "Taken from earlier steps": "Aus früheren Schritten übernommen",
    "the class median of step {position} ({n} group). It is filled in for every run.":
        "der Kursmedian von Schritt {position} ({n} Gruppe). Er wird für jede Messung eingesetzt.",
    "the class median of step {position} ({n} groups). It is filled in for every run.":
        "der Kursmedian von Schritt {position} ({n} Gruppen). Er wird für jede Messung eingesetzt.",
    "waiting for step {position}. No group has submitted there yet.":
        "wartet auf Schritt {position}. Dort hat noch keine Gruppe abgegeben.",
    "Measurements": "Messwerte",
    "Run {i}": "Messung {i}",
    "{label}, run {i}, taken from step {position}": "{label}, Messung {i}, aus Schritt {position} übernommen",
    "{label}, run {i}": "{label}, Messung {i}",
    "Decimal point or comma both work. The grey numbers are examples, not your values.":
        "Dezimalpunkt und Komma funktionieren beide. Die grauen Zahlen sind Beispiele, nicht Ihre Werte.",
    "Submit and lock values": "Werte absenden und sperren",

    # entry checks (errors and notes) -------------------------------------------------
    "Choose your group from the list.": "Wählen Sie Ihre Gruppe aus der Liste.",
    "Group {code} has already submitted for this step. Submitted values are locked; ask the teacher if a value must be corrected.":
        "Gruppe {code} hat für diesen Schritt bereits abgegeben. Abgegebene Werte sind gesperrt; wenden Sie sich an die Kursleitung, wenn ein Wert korrigiert werden muss.",
    "Group code: use 2 to 12 letters, digits or hyphens, for example G31. No names.":
        "Gruppenkennung: 2 bis 12 Buchstaben, Ziffern oder Bindestriche, zum Beispiel G31. Keine Namen.",
    "Group {code} has already submitted for this experiment. Submitted values are locked; ask the assistant if a value must be corrected.":
        "Gruppe {code} hat für diesen Versuch bereits abgegeben. Abgegebene Werte sind gesperrt; wenden Sie sich an die Betreuung, wenn ein Wert korrigiert werden muss.",
    "Choose your lab station.": "Wählen Sie Ihren Arbeitsplatz.",
    "{label} comes from step {position}, which has no results yet. Wait until a group of that step has submitted.":
        "{label} kommt aus Schritt {position}, für den es noch keine Ergebnisse gibt. Warten Sie, bis dort eine Gruppe abgegeben hat.",
    "{run}: enter a number for {label}.": "{run}: Bitte eine Zahl für {label} eintragen.",
    "{run}: {label} {value}{unit} is too large. Was it entered in the thousandth unit (for example mg instead of g)?":
        "{run}: {label} {value}{unit} ist zu groß. Wurde der Wert in der tausendfach kleineren Einheit eingetragen (zum Beispiel mg statt g)?",
    "{run}: {label} {value}{unit} is too small. Was it entered in the larger unit (for example L instead of mL)?":
        "{run}: {label} {value}{unit} ist zu klein. Wurde der Wert in der größeren Einheit eingetragen (zum Beispiel L statt mL)?",
    "{run}: {label} must be between {lo} and {hi}{unit}.": "{run}: {label} muss zwischen {lo} und {hi}{unit} liegen.",
    "{run}: {a} must be larger than {b}. Were the two values swapped?":
        "{run}: {a} muss größer sein als {b}. Wurden die beiden Werte vertauscht?",
    "{run}: {symbol} = {value}{unit} is far from the expected {expected}{unit}. Check the values once more.":
        "{run}: {symbol} = {value}{unit} liegt weit vom erwarteten Wert {expected}{unit} entfernt. Bitte die Werte noch einmal prüfen.",

    # result ------------------------------------------------------------------------
    "Group {code}": "Gruppe {code}",
    "Group {code}, station {station}": "Gruppe {code}, Platz {station}",
    "Spread between runs: RSD {rsd} %": "Streuung der Messungen: RSD {rsd} %",
    "Submitted {time} UTC. Values are locked.": "Abgegeben {time} UTC. Die Werte sind gesperrt.",
    "Synthetic demo data.": "Synthetische Demodaten.",
    "Endpoint reached: a clean result.": "Endpunkt erreicht: ein sauberes Ergebnis.",
    "Your runs agree with each other and with the class.": "Ihre Messungen stimmen untereinander und mit dem Kurs überein.",
    "No other group is closer to the class median.": "Keine andere Gruppe liegt näher am Kursmedian.",
    "You are closer to the class median than {p} % of the other groups.":
        "Sie liegen näher am Kursmedian als {p} % der anderen Gruppen.",
    "{k} of {n} groups are in the class zone (green). Pink is you.":
        "{k} von {n} Gruppen liegen im Kursbereich (grün). Pink sind Sie.",
    "{n} thing worth a second look": "{n} Punkt, der einen zweiten Blick lohnt",
    "{n} things worth a second look": "{n} Punkte, die einen zweiten Blick lohnen",
    "Usually it comes down to one small slip that is quick to find. The hints below start with the most likely one.":
        "Meist steckt ein kleiner Fehler dahinter, der schnell gefunden ist. Die Hinweise beginnen mit dem wahrscheinlichsten.",
    "{k} of {n} groups are in the class zone so far.": "{k} von {n} Gruppen liegen bisher im Kursbereich.",
    "Findings": "Hinweise",
    "Rule-based checks. They point to likely causes; they do not grade.":
        "Regelbasierte Prüfungen. Sie zeigen wahrscheinliche Ursachen und bewerten nicht.",
    "Notes on your entry": "Anmerkungen zu Ihrer Eingabe",
    "Your result against the class": "Ihr Ergebnis im Vergleich zum Kurs",
    "Each dot is one group's mean. The shaded zone is the class median ±3 robust standard deviations ({n} groups). Your group is the pink dot.":
        "Jeder Punkt ist der Mittelwert einer Gruppe. Der schattierte Bereich ist der Kursmedian ±3 robuste Standardabweichungen ({n} Gruppen). Ihre Gruppe ist der pinke Punkt.",
    "Fewer than 5 groups have submitted, so there is no class comparison yet.":
        "Weniger als 5 Gruppen haben abgegeben, daher gibt es noch keinen Kursvergleich.",
    "Run": "Messung",

    # findings ------------------------------------------------------------------------
    "Possible typo": "Möglicher Tippfehler",
    "Runs disagree": "Messungen streuen",
    "Lower than the class": "Niedriger als der Kurs",
    "Higher than the class": "Höher als der Kurs",
    "Station effect": "Arbeitsplatz-Effekt",
    "Outside the usual range": "Außerhalb des üblichen Bereichs",
    "Likely causes, most specific first": "Wahrscheinliche Ursachen, die spezifischste zuerst",
    "Rule: {rule}": "Regel: {rule}",
    "No findings. The runs agree with each other and with the class.":
        "Keine Hinweise. Die Messungen stimmen untereinander und mit dem Kurs überein.",
    "Run {i}: {label} {old}{unit} may be a typo for {new}{unit}. With {new}{unit} this run gives {symbol} = {result}, in line with the other runs.":
        "Messung {i}: {label} {old}{unit} könnte ein Tippfehler für {new}{unit} sein. Mit {new}{unit} ergibt diese Messung {symbol} = {result}, passend zu den anderen Messungen.",
    "Swapping two digits of one value makes this run agree with the others within {tol} %.":
        "Das Vertauschen zweier Ziffern eines Werts bringt diese Messung auf {tol} % an die anderen heran.",
    "The runs disagree: relative standard deviation {rsd} %.":
        "Die Messungen streuen: relative Standardabweichung {rsd} %.",
    "RSD above {limit} % between the runs of one group.": "RSD über {limit} % zwischen den Messungen einer Gruppe.",
    "The endpoint or reading was judged differently between runs.":
        "Endpunkt oder Ablesung wurden in den Messungen unterschiedlich beurteilt.",
    "Reading error (parallax, a drop hanging at the tip, balance not settled).":
        "Ablesefehler (Parallaxe, ein Tropfen an der Spitze, Waage nicht zur Ruhe gekommen).",
    "A value written down or typed incorrectly.": "Ein Wert wurde falsch notiert oder eingetippt.",
    "Station {station} stands out: the median of its groups is {dev} against the class. Your result may be affected by the equipment.":
        "Platz {station} fällt auf: Der Median seiner Gruppen liegt {dev} gegenüber dem Kurs. Ihr Ergebnis könnte von der Ausstattung beeinflusst sein.",
    "Station median beyond three standard errors of the class median.":
        "Median des Arbeitsplatzes mehr als drei Standardfehler vom Kursmedian entfernt.",
    "Check the balance, burette or glassware at this station with the assistant.":
        "Waage, Bürette oder Glasgeräte an diesem Platz gemeinsam mit der Betreuung prüfen.",
    "Equipment at station {station}: the median of all groups at this station is also high ({dev} against the class).":
        "Ausstattung an Platz {station}: Der Median aller Gruppen an diesem Platz ist ebenfalls zu hoch ({dev} gegenüber dem Kurs).",
    "Equipment at station {station}: the median of all groups at this station is also low ({dev} against the class).":
        "Ausstattung an Platz {station}: Der Median aller Gruppen an diesem Platz ist ebenfalls zu niedrig ({dev} gegenüber dem Kurs).",
    "See the possible typo above first.": "Prüfen Sie zuerst den möglichen Tippfehler oben.",
    "{symbol} = {value} is higher than the class (median {median}, robust z = {z}).":
        "{symbol} = {value} liegt höher als der Kurs (Median {median}, robuster z-Wert = {z}).",
    "{symbol} = {value} is lower than the class (median {median}, robust z = {z}).":
        "{symbol} = {value} liegt niedriger als der Kurs (Median {median}, robuster z-Wert = {z}).",
    "Robust z-score beyond ±{limit} against {n} groups.": "Robuster z-Wert jenseits von ±{limit} im Vergleich zu {n} Gruppen.",
    "{symbol} = {value} is outside the usual range {lo} to {hi}.":
        "{symbol} = {value} liegt außerhalb des üblichen Bereichs {lo} bis {hi}.",
    "Result more than {tol} % away from the expected {expected}.":
        "Ergebnis mehr als {tol} % vom erwarteten Wert {expected} entfernt.",

    # class and stations --------------------------------------------------------------
    "For assistants: every group's result, groups with findings first. Look here before signing the Testat.":
        "Für die Betreuung: das Ergebnis jeder Gruppe, Gruppen mit Hinweisen zuerst. Vor dem Testat hier nachsehen.",
    "As teacher you can delete a wrong entry so the group can enter it again.":
        "Als Kursleitung können Sie einen falschen Eintrag löschen, damit die Gruppe ihn neu eintragen kann.",
    "Download CSV": "CSV herunterladen",
    "Each dot is one group. Red dots have at least one finding. Shaded zone: class median ±3 robust standard deviations.":
        "Jeder Punkt ist eine Gruppe. Rote Punkte haben mindestens einen Hinweis. Schattierter Bereich: Kursmedian ±3 robuste Standardabweichungen.",
    "No results yet.": "Noch keine Ergebnisse.",
    "Enter the first values": "Die ersten Werte eintragen",
    "Station": "Platz",
    "Robust z": "Robuster z-Wert",
    "Delete the entry of group {code}? The group can then enter its values again.":
        "Eintrag von Gruppe {code} löschen? Die Gruppe kann ihre Werte dann neu eintragen.",
    "Delete entry": "Eintrag löschen",
    "All groups": "Alle Gruppen",
    "Result of every group": "Ergebnis jeder Gruppe",
    "Results by lab station": "Ergebnisse nach Arbeitsplatz",
    "Result of group {code} against the class": "Ergebnis von Gruppe {code} im Vergleich zum Kurs",
    "class median {value}": "Kursmedian {value}",
    "When most groups at one station deviate in the same direction, the equipment is a more likely cause than the students.":
        "Wenn die meisten Gruppen an einem Platz in dieselbe Richtung abweichen, ist eher die Ausstattung die Ursache als die Studierenden.",
    "One row per station. A red station name means its groups deviate together.":
        "Eine Zeile pro Arbeitsplatz. Ein roter Platzname bedeutet, dass seine Gruppen gemeinsam abweichen.",
    "Median": "Median",
    "Against the class": "Gegenüber dem Kurs",
    "Status": "Status",
    "Check equipment": "Ausstattung prüfen",
    "In line": "Unauffällig",
    "Too few groups to compare": "Zu wenige Gruppen für einen Vergleich",
    "Rule: a station is flagged when its median differs from the class median by more than three standard errors of a median.":
        "Regel: Ein Arbeitsplatz wird markiert, wenn sein Median um mehr als drei Standardfehler eines Medians vom Kursmedian abweicht.",
    "At least 5 group results are needed before stations can be compared.":
        "Für einen Vergleich der Arbeitsplätze sind mindestens 5 Gruppenergebnisse nötig.",

    # about -------------------------------------------------------------------------
    "About Lab Protocol": "Über Lab Protocol",
    "About this demo": "Über diese Demo",
    "A portfolio project that digitises the paper protocol of basic chemistry practicals: checked entry at the bench, automatic calculation, comparison with the class and rule-based hints on likely errors.":
        "Ein Portfolio-Projekt, das das Papierprotokoll im chemischen Grundpraktikum digitalisiert: geprüfte Eingabe am Platz, automatische Berechnung, Vergleich mit dem Kurs und regelbasierte Hinweise auf wahrscheinliche Fehler.",
    "How the checks work": "So funktionieren die Prüfungen",
    "Entry checks": "Eingabeprüfungen",
    "block impossible values, such as an end reading below the start reading or a mass typed in milligrams, and note unusual ones.":
        "blockieren unmögliche Werte, etwa einen Endstand unter dem Anfangsstand oder eine in Milligramm eingetippte Masse, und weisen auf ungewöhnliche hin.",
    "Class comparison": "Kursvergleich",
    "uses the median and the median absolute deviation, so a few wrong results do not move the reference.":
        "nutzt Median und mittlere absolute Abweichung, sodass einzelne falsche Ergebnisse den Bezugswert nicht verschieben.",
    "Station check": "Arbeitsplatz-Prüfung",
    "compares the median of each lab station with the class to find faulty equipment.":
        "vergleicht den Median jedes Arbeitsplatzes mit dem Kurs, um fehlerhafte Ausstattung zu finden.",
    "Typo check": "Tippfehler-Prüfung",
    "tests whether swapping two digits of one value makes a run agree with the others.":
        "testet, ob das Vertauschen zweier Ziffern eines Werts eine Messung mit den anderen in Einklang bringt.",
    "No AI model is used in this version. Every finding names the rule behind it.":
        "In dieser Version wird kein KI-Modell verwendet. Jeder Hinweis nennt die Regel, auf der er beruht.",
    "Courses and chained steps": "Kurse und verkettete Schritte",
    "A teacher creates a course with two passwords: a teacher password to set up steps and correct entries, and a class password for the students. Students see every group's results in the course and enter the values of their own group. A step can take a value from an earlier step, for example the vinegar titration uses the NaOH factor that other groups determined; the class median of the earlier step is filled in and stored with each run.":
        "Die Kursleitung legt einen Kurs mit zwei Passwörtern an: einem Passwort der Kursleitung, um Schritte einzurichten und Einträge zu korrigieren, und einem Kurspasswort für die Studierenden. Die Studierenden sehen die Ergebnisse aller Gruppen im Kurs und tragen die Werte ihrer eigenen Gruppe ein. Ein Schritt kann einen Wert aus einem früheren Schritt übernehmen, zum Beispiel nutzt die Essig-Titration den NaOH-Faktor, den andere Gruppen bestimmt haben; der Kursmedian des früheren Schritts wird eingesetzt und mit jeder Messung gespeichert.",
    "Your own experiments": "Eigene Versuche",
    "Anyone can create an experiment from a template or from scratch. Formulas are checked before they are stored and may only contain numbers, symbols and basic arithmetic, so they cannot run other code.":
        "Alle können einen Versuch aus einer Vorlage oder ganz neu erstellen. Formeln werden vor dem Speichern geprüft und dürfen nur Zahlen, Symbole und Grundrechenarten enthalten, sodass sie keinen anderen Code ausführen können.",
    "Languages": "Sprachen",
    "The interface and the built-in experiments are available in German and English. Experiments created in the builder are shown in the language they were written in.":
        "Oberfläche und mitgelieferte Versuche gibt es auf Deutsch und Englisch. Selbst erstellte Versuche erscheinen in der Sprache, in der sie geschrieben wurden.",
    "Privacy": "Datenschutz",
    "The demo contains only synthetic data. Groups are identified by codes; no names are collected.":
        "Die Demo enthält nur synthetische Daten. Gruppen werden über Kennungen geführt; Namen werden nicht erhoben.",
    "No tracking. Two cookies are used, both technically necessary: one remembers the language you chose, the other is set when you open a course and remembers which courses this browser may open and in which role. The course cookie is signed, so it cannot be edited.":
        "Kein Tracking. Es werden zwei technisch notwendige Cookies verwendet: Eines speichert die gewählte Sprache, das andere wird beim Öffnen eines Kurses gesetzt und merkt sich, welche Kurse dieser Browser in welcher Rolle öffnen darf. Das Kurs-Cookie ist signiert und kann daher nicht verändert werden.",
    "Course passwords are stored only as salted hashes (PBKDF2). Fonts are stored with the app; nothing is loaded from other servers.":
        "Kurspasswörter werden nur als gesalzene Hashes (PBKDF2) gespeichert. Schriften liegen bei der App; es wird nichts von anderen Servern geladen.",
    "A public deployment needs an Impressum and a privacy notice for the server logs.":
        "Ein öffentlicher Betrieb erfordert ein Impressum und eine Datenschutzerklärung für die Server-Logs.",
    "Safety": "Sicherheit",
    "This is a software demo, not an official lab instruction. Experiments are carried out only under supervision and according to the safety data sheets.":
        "Dies ist eine Software-Demo, keine offizielle Versuchsanleitung. Versuche werden nur unter Aufsicht und nach den Sicherheitsdatenblättern durchgeführt.",
    "Credits": "Nachweise",
    "Typeface IBM Plex, licensed under the SIL Open Font License.": "Schrift IBM Plex, lizenziert unter der SIL Open Font License.",

    # courses -------------------------------------------------------------------------
    "A course keeps one practical's data together. Groups join with the class password, see everyone's results and enter the values of their own group. Long experiments run as a chain of steps.":
        "Ein Kurs hält die Daten eines Praktikums zusammen. Gruppen treten mit dem Kurspasswort bei, sehen die Ergebnisse aller und tragen die Werte ihrer eigenen Gruppe ein. Lange Versuche laufen als Kette von Schritten.",
    "Join your course": "Kurs beitreten",
    "Course code or password is not right. Check both and try again.":
        "Kurscode oder Passwort stimmt nicht. Bitte beides prüfen und erneut versuchen.",
    "Course code": "Kurscode",
    "Password": "Passwort",
    "Students use the class password, teachers their own.": "Studierende nutzen das Kurspasswort, die Kursleitung ihr eigenes.",
    "Open course": "Kurs öffnen",
    "Teaching a practical?": "Sie betreuen ein Praktikum?",
    "Create a course, set up its groups and the chain of experiments, and share the code and the class password with your students.":
        "Legen Sie einen Kurs an, richten Sie Gruppen und die Versuchskette ein und geben Sie Code und Kurspasswort an Ihre Studierenden weiter.",
    "Create a course": "Kurs anlegen",
    "Try the demo course": "Demokurs ausprobieren",
    "Class password": "Kurspasswort",
    "Teacher password": "Passwort der Kursleitung",
    "Two passwords keep the roles apart: yours lets you set up steps and correct entries, the class password lets students see the course and enter their group's values.":
        "Zwei Passwörter trennen die Rollen: Mit Ihrem richten Sie Schritte ein und korrigieren Einträge, mit dem Kurspasswort sehen Studierende den Kurs und tragen die Werte ihrer Gruppe ein.",
    "Before creating the course, fix these:": "Bitte vor dem Anlegen korrigieren:",
    "Course name": "Kursname",
    "General chemistry lab, winter term": "Grundpraktikum Allgemeine Chemie, Wintersemester",
    "Number of groups": "Anzahl der Gruppen",
    "Groups are named G01, G02 and so on.": "Die Gruppen heißen G01, G02 und so weiter.",
    "Only for you. At least 6 characters.": "Nur für Sie. Mindestens 6 Zeichen.",
    "Share it with your students.": "Geben Sie es an Ihre Studierenden weiter.",
    "Create course": "Kurs anlegen",
    "Passwords are stored only as salted hashes. They cannot be recovered, so note them somewhere safe.":
        "Passwörter werden nur als gesalzene Hashes gespeichert. Sie lassen sich nicht wiederherstellen, notieren Sie sie also an einem sicheren Ort.",
    "Give the course a name.": "Geben Sie dem Kurs einen Namen.",
    "Number of groups: between 2 and 40.": "Anzahl der Gruppen: zwischen 2 und 40.",
    "Number of lab stations: between 1 and 20.": "Anzahl der Arbeitsplätze: zwischen 1 und 20.",
    "Both passwords need at least {n} characters.": "Beide Passwörter brauchen mindestens {n} Zeichen.",
    "The teacher password must differ from the class password.":
        "Das Passwort der Kursleitung muss sich vom Kurspasswort unterscheiden.",
    "This course is protected. Enter the class password from your teacher.":
        "Dieser Kurs ist geschützt. Geben Sie das Kurspasswort Ihrer Kursleitung ein.",
    "That password is not right for this course.": "Dieses Passwort passt nicht zu diesem Kurs.",
    "Teachers use their own password here.": "Die Kursleitung nutzt hier ihr eigenes Passwort.",
    "{groups} groups, {stations} lab stations. Each step is one part of the experiment; a later step can take its starting value from an earlier step's class result.":
        "{groups} Gruppen, {stations} Arbeitsplätze. Jeder Schritt ist ein Teil des Versuchs; ein späterer Schritt kann seinen Ausgangswert aus dem Kursergebnis eines früheren Schritts übernehmen.",
    "Signed in as": "Angemeldet als",
    "teacher": "Kursleitung",
    "class": "Teilnehmende",
    "Leave course on this device": "Kurs auf diesem Gerät verlassen",
    "Share with your students:": "Für Ihre Studierenden:",
    "the course code": "der Kurscode",
    "and the class password. They open Courses, enter both and see this page.":
        "und das Kurspasswort. Sie öffnen „Kurse“, geben beides ein und sehen diese Seite.",
    "{n} run per group": "{n} Messung pro Gruppe",
    "{n} runs per group": "{n} Messungen pro Gruppe",
    "{label} comes from the result of step {position}": "{label} stammt aus dem Ergebnis von Schritt {position}",
    "Groups in this step": "Gruppen in diesem Schritt",
    "submitted": "abgegeben",
    "not submitted yet": "noch nicht abgegeben",
    "Class result so far:": "Bisheriges Kursergebnis:",
    "median of {n} group.": "Median von {n} Gruppe.",
    "median of {n} groups.": "Median von {n} Gruppen.",
    "Delete step {n} and all its entries?": "Schritt {n} und alle Einträge löschen?",
    "Delete step": "Schritt löschen",
    "No steps yet. Add the first part of your experiment.": "Noch keine Schritte. Fügen Sie den ersten Teil Ihres Versuchs hinzu.",
    "Your teacher has not added any steps yet.": "Die Kursleitung hat noch keine Schritte angelegt.",
    "Add a step": "Schritt hinzufügen",
    "New step": "Neuer Schritt",
    "A step is one part of the experiment, done by some of the groups. If it needs a value that an earlier step measures, link it: the class result of that step is filled in for the groups automatically.":
        "Ein Schritt ist ein Teil des Versuchs, den einige der Gruppen durchführen. Braucht er einen Wert, den ein früherer Schritt misst, verknüpfen Sie ihn: Das Kursergebnis jenes Schritts wird für die Gruppen automatisch eingesetzt.",
    "Choose the experiment": "Versuch wählen",
    "Any experiment of the catalog, including your own from Create experiment.":
        "Jeder Versuch aus dem Katalog, auch eigene aus „Versuch erstellen“.",
    "Name of the step": "Name des Schritts",
    "For example “Find the factor of our NaOH solution”. Leave empty to use the experiment's name.":
        "Zum Beispiel „Faktor unserer NaOH-Lösung bestimmen“. Leer lassen, um den Namen des Versuchs zu verwenden.",
    "Groups doing this step": "Gruppen in diesem Schritt",
    "(has a step)": "(hat schon einen Schritt)",
    "Values from earlier steps": "Werte aus früheren Schritten",
    "For each value, choose whether groups measure it or it comes from an earlier step's class median.":
        "Wählen Sie für jeden Wert, ob die Gruppen ihn messen oder ob er aus dem Kursmedian eines früheren Schritts stammt.",
    "Value": "Wert",
    "Source": "Herkunft",
    "Groups measure it": "Die Gruppen messen ihn",
    "Result of step {n}": "Ergebnis von Schritt {n}",
    "Add step": "Schritt hinzufügen",
    "Choose at least one group for this step.": "Wählen Sie mindestens eine Gruppe für diesen Schritt.",
    "A later step takes a value from this step. Remove that step first.":
        "Ein späterer Schritt übernimmt einen Wert aus diesem Schritt. Entfernen Sie zuerst jenen Schritt.",
    "Demo course: acid-base chain": "Demokurs: Säure-Base-Kette",
    "Find the factor of our NaOH solution": "Faktor unserer NaOH-Lösung bestimmen",
    "Acetic acid in the class vinegar": "Essigsäure im Kurs-Essig",

    # errors (HTTP) -------------------------------------------------------------------
    "This experiment does not exist.": "Diesen Versuch gibt es nicht.",
    "This submission does not exist.": "Diese Abgabe gibt es nicht.",
    "Built-in experiments cannot be deleted.": "Mitgelieferte Versuche können nicht gelöscht werden.",
    "This experiment is used in a course step. Remove the step first.":
        "Dieser Versuch wird in einem Kursschritt verwendet. Entfernen Sie zuerst den Schritt.",
    "No course with this code.": "Es gibt keinen Kurs mit diesem Code.",
    "This step does not exist in the course.": "Diesen Schritt gibt es in diesem Kurs nicht.",
    "This submission does not exist in a course.": "Diese Abgabe gehört zu keinem Kurs.",

    # builder -------------------------------------------------------------------------
    "Create an experiment": "Versuch erstellen",
    "Describe what groups measure and how the result is calculated. The app then checks entries, compares groups and flags likely errors for your experiment, as it does for the built-in ones.":
        "Beschreiben Sie, was die Gruppen messen und wie das Ergebnis berechnet wird. Die App prüft dann Eingaben, vergleicht Gruppen und weist auf wahrscheinliche Fehler hin – genau wie bei den mitgelieferten Versuchen.",
    "Before saving, fix these:": "Bitte vor dem Speichern korrigieren:",
    "Start from": "Ausgangspunkt",
    "A template fills in a typical set of quantities and a formula you can change. To adapt an existing experiment, open it and choose “Copy and edit”.":
        "Eine Vorlage füllt typische Messgrößen und eine Formel aus, die Sie ändern können. Um einen vorhandenen Versuch anzupassen, öffnen Sie ihn und wählen „Kopieren und bearbeiten“.",
    "like “{title}”": "wie „{title}“",
    "Blank": "Leer",
    "Start with empty fields": "Mit leeren Feldern beginnen",
    "About the experiment": "Zum Versuch",
    "Name": "Name",
    "For example “Chloride in tap water by Mohr titration”.": "Zum Beispiel „Chlorid im Leitungswasser nach Mohr“.",
    "Category": "Kategorie",
    "1 to 6 repetitions.": "1 bis 6 Wiederholungen.",
    "How many benches or setups.": "Wie viele Plätze oder Aufbauten.",
    "Short description": "Kurzbeschreibung",
    "One or two sentences on the goal.": "Ein oder zwei Sätze zum Ziel.",
    "One step per line.": "Ein Schritt pro Zeile.",
    "What groups measure": "Was die Gruppen messen",
    "One row per value that groups read or weigh in each run. The symbol is what you use in the formula. Leave unused rows empty.":
        "Eine Zeile pro Wert, den die Gruppen in jeder Messung ablesen oder wiegen. Das Symbol verwenden Sie in der Formel. Nicht benötigte Zeilen leer lassen.",
    "Min": "Min",
    "Max": "Max",
    "Example": "Beispiel",
    "Burette end reading": "Bürettenstand am Ende",
    "none": "keine",
    "Constants": "Konstanten",
    "Fixed numbers the formula needs, such as molar masses. Optional.":
        "Feste Zahlen, die die Formel braucht, etwa molare Massen. Optional.",
    "Molar mass of KHP": "Molare Masse von KHP",
    "Result": "Ergebnis",
    "Write the formula with the symbols above and + − * / ^ and brackets. sqrt, log, log10 and exp are also available.":
        "Schreiben Sie die Formel mit den Symbolen oben sowie + − * / ^ und Klammern. Auch sqrt, log, log10 und exp stehen zur Verfügung.",
    "Formula": "Formel",
    "Example: {formula}": "Beispiel: {formula}",
    "Name of the result": "Name des Ergebnisses",
    "For example “Chloride content”.": "Zum Beispiel „Chloridgehalt“.",
    "Shown large, for example β or f.": "Wird groß angezeigt, zum Beispiel β oder f.",
    "For example mg/L. Leave empty if none.": "Zum Beispiel mg/L. Leer lassen, wenn keine.",
    "The value a careful group should get.": "Der Wert, den eine sorgfältige Gruppe erhalten sollte.",
    "Usual range ± %": "Üblicher Bereich ± %",
    "Results outside it are noted.": "Ergebnisse außerhalb werden vermerkt.",
    "Checks and likely causes": "Prüfungen und wahrscheinliche Ursachen",
    "Rules between values": "Regeln zwischen Werten",
    "One per line, for example V_end > V_start. Entries breaking a rule are not saved.":
        "Eine pro Zeile, zum Beispiel V_end > V_start. Eingaben, die eine Regel verletzen, werden nicht gespeichert.",
    "Allowed spread between runs (RSD %)": "Zulässige Streuung der Messungen (RSD %)",
    "Above this, the runs of a group are flagged as disagreeing.":
        "Darüber werden die Messungen einer Gruppe als streuend markiert.",
    "Smallest class spread": "Kleinste Kursstreuung",
    "In result units. Leave empty for 0.3 % of the expected result.":
        "In der Einheit des Ergebnisses. Leer lassen für 0,3 % des erwarteten Ergebnisses.",
    "If a result is too low, likely causes": "Wahrscheinliche Ursachen, wenn ein Ergebnis zu niedrig ist",
    "If a result is too high, likely causes": "Wahrscheinliche Ursachen, wenn ein Ergebnis zu hoch ist",
    "One per line, most common first.": "Eine pro Zeile, die häufigste zuerst.",
    "Test with the example values": "Test mit den Beispielwerten",
    "Expected {value}. If the two are far apart, check the formula and the units.":
        "Erwartet: {value}. Liegen beide weit auseinander, prüfen Sie Formel und Einheiten.",
    "Test with example values": "Mit Beispielwerten testen",
    "Save experiment": "Versuch speichern",
    "Copy of ": "Kopie von ",
    "{label}: enter a number.": "{label}: Bitte eine Zahl eintragen.",
    "Decimals of the result": "Nachkommastellen des Ergebnisses",
    "Allowed spread between runs": "Zulässige Streuung der Messungen",
    "Quantity {i} ({key}): fill in min, max, decimals and example as numbers.":
        "Messgröße {i} ({key}): Min, Max, Nachkommastellen und Beispiel als Zahlen eintragen.",
    "no symbol": "ohne Symbol",
    "Constant {i} ({key}): enter its value as a number.": "Konstante {i} ({key}): Wert als Zahl eintragen.",
    "Rule '{line}': write it as 'A > B', for example V_end > V_start.":
        "Regel „{line}“: als „A > B“ schreiben, zum Beispiel V_end > V_start.",

    # experiment definition checks -----------------------------------------------------
    "Give the experiment a name.": "Geben Sie dem Versuch einen Namen.",
    "Choose a category.": "Wählen Sie eine Kategorie.",
    "Runs per group must be between 1 and 6.": "Messungen pro Gruppe: zwischen 1 und 6.",
    "Number of lab stations must be between 1 and 20.": "Anzahl der Arbeitsplätze: zwischen 1 und 20.",
    "Add at least one measured quantity.": "Fügen Sie mindestens eine Messgröße hinzu.",
    "Symbol '{key}': start with a letter, then letters, digits or _ (max. 20 characters).":
        "Symbol „{key}“: mit einem Buchstaben beginnen, danach Buchstaben, Ziffern oder _ (max. 20 Zeichen).",
    "Symbol '{key}' is used twice.": "Symbol „{key}“ wird zweimal verwendet.",
    "Quantity '{key}' needs a name.": "Messgröße „{key}“ braucht einen Namen.",
    "Quantity '{key}': the minimum must be smaller than the maximum.":
        "Messgröße „{key}“: Das Minimum muss kleiner als das Maximum sein.",
    "Quantity '{key}': decimals must be between 0 and 6.":
        "Messgröße „{key}“: Nachkommastellen zwischen 0 und 6.",
    "Quantity '{key}': the example value must lie within min and max.":
        "Messgröße „{key}“: Der Beispielwert muss zwischen Min und Max liegen.",
    "Constant symbol '{key}' is not valid.": "Konstantensymbol „{key}“ ist ungültig.",
    "Rule '{a} > {b}': '{key}' is not a measured quantity.":
        "Regel „{a} > {b}“: „{key}“ ist keine Messgröße.",
    "The expected result must not be zero.": "Das erwartete Ergebnis darf nicht null sein.",
    "The usual range must be between 0 and 100 %.": "Der übliche Bereich muss zwischen 0 und 100 % liegen.",
    "The smallest spread must be larger than zero.": "Die kleinste Streuung muss größer als null sein.",
    "The allowed spread between runs must be larger than zero.":
        "Die zulässige Streuung der Messungen muss größer als null sein.",
    "Formula: {error}": "Formel: {error}",

    # formula errors ------------------------------------------------------------------
    "The formula is empty.": "Die Formel ist leer.",
    "The formula is longer than {n} characters.": "Die Formel ist länger als {n} Zeichen.",
    "The formula is not a valid expression. Check brackets and operators.":
        "Die Formel ist kein gültiger Ausdruck. Prüfen Sie Klammern und Operatoren.",
    "Powers must use a number between -10 and 10 as exponent.":
        "Potenzen brauchen eine Zahl zwischen -10 und 10 als Exponenten.",
    "Unknown name '{name}'. Use the symbols of your quantities and constants.":
        "Unbekannter Name „{name}“. Verwenden Sie die Symbole Ihrer Messgrößen und Konstanten.",
    "Only numbers, symbols, + - * / ^ and sqrt, log, log10, exp, abs, min, max are allowed.":
        "Erlaubt sind nur Zahlen, Symbole, + - * / ^ sowie sqrt, log, log10, exp, abs, min, max.",
    "Unsupported expression.": "Nicht unterstützter Ausdruck.",
    "Division by zero with these values.": "Division durch null mit diesen Werten.",
    "The formula cannot be calculated with these values.": "Die Formel lässt sich mit diesen Werten nicht berechnen.",
    "The formula gives no real number with these values.": "Die Formel ergibt mit diesen Werten keine reelle Zahl.",

    # built-in experiment: NaOH titer ------------------------------------------------------
    "Titer of 0.1 mol/L sodium hydroxide": "Titerbestimmung von 0,1 mol/L Natronlauge",
    "Find the actual concentration of a NaOH solution by titrating a weighed primary standard, KHP. The result is the factor f that all later titrations with this solution use.":
        "Bestimmung der tatsächlichen Konzentration einer Natronlauge durch Titration einer eingewogenen Urtitersubstanz, Kaliumhydrogenphthalat (KHP). Das Ergebnis ist der Faktor f, mit dem alle späteren Titrationen mit dieser Lösung rechnen.",
    "Mass of KHP": "Einwaage KHP",
    "Analytical balance, 4 decimals.": "Analysenwaage, 4 Nachkommastellen.",
    "Burette start reading": "Bürettenstand am Anfang",
    "Before the titration.": "Vor der Titration.",
    "At the first lasting pink.": "Beim ersten bleibenden Rosa.",
    "Nominal concentration": "Sollkonzentration",
    "Factor": "Faktor",
    "Endpoint overshot: titrated past the first faint, lasting pink.":
        "Endpunkt übertitriert: über das erste schwache, bleibende Rosa hinaus titriert.",
    "Burette not rinsed with the NaOH solution, so the titrant was diluted by water.":
        "Bürette nicht mit der Natronlauge vorgespült, sodass die Maßlösung durch Wasser verdünnt wurde.",
    "Air bubble in the burette tip that escaped during the titration.":
        "Luftblase in der Bürettenspitze, die während der Titration entwichen ist.",
    "KHP not dried: the weighed mass contains moisture, so fewer moles were titrated.":
        "KHP nicht getrocknet: Die Einwaage enthält Feuchtigkeit, sodass weniger Stoffmenge titriert wurde.",
    "Endpoint taken too early: the pink faded within about 30 seconds.":
        "Endpunkt zu früh abgelesen: Das Rosa verblasste innerhalb von etwa 30 Sekunden.",
    "Part of the KHP stayed on the weighing boat and never reached the flask.":
        "Ein Teil des KHP blieb im Wägeschiffchen und gelangte nie in den Kolben.",
    "Weigh about 0.4 g of dried KHP on the analytical balance.":
        "Etwa 0,4 g getrocknetes KHP auf der Analysenwaage einwiegen.",
    "Dissolve it in about 50 mL of water and add two drops of phenolphthalein.":
        "In etwa 50 mL Wasser lösen und zwei Tropfen Phenolphthalein zugeben.",
    "Read the burette, titrate to the first faint pink that lasts 30 seconds, read again.":
        "Bürette ablesen, bis zum ersten schwachen Rosa titrieren, das 30 Sekunden bestehen bleibt, erneut ablesen.",
    "Repeat with two more portions of KHP.": "Mit zwei weiteren Portionen KHP wiederholen.",

    # built-in experiment: vinegar --------------------------------------------------------
    "Acetic acid in vinegar": "Essigsäuregehalt von Speiseessig",
    "Determine how much acetic acid a vinegar contains by titrating a diluted sample with the NaOH solution of known factor.":
        "Bestimmung des Essigsäuregehalts eines Speiseessigs durch Titration einer verdünnten Probe mit Natronlauge bekannten Faktors.",
    "Aliquot of diluted vinegar": "Aliquot des verdünnten Essigs",
    "Volume pipetted from the 1:10 dilution.": "Aus der 1:10-Verdünnung pipettiertes Volumen.",
    "Factor of the NaOH solution": "Faktor der Natronlauge",
    "From the titer experiment.": "Aus der Titerbestimmung.",
    "Nominal NaOH concentration": "Sollkonzentration der Natronlauge",
    "Molar mass of acetic acid": "Molare Masse von Essigsäure",
    "Dilution factor": "Verdünnungsfaktor",
    "Acetic acid content": "Essigsäuregehalt",
    "Endpoint taken too early: the pink faded again.": "Endpunkt zu früh abgelesen: Das Rosa verschwand wieder.",
    "Pipette rinsed with water instead of sample, so the aliquot was diluted.":
        "Pipette mit Wasser statt mit Probe vorgespült, sodass das Aliquot verdünnt wurde.",
    "Pipette filled below the mark: less sample than noted.": "Pipette unter die Marke gefüllt: weniger Probe als notiert.",
    "Nominal concentration used instead of the measured factor (f = 1).":
        "Mit der Sollkonzentration statt dem bestimmten Faktor gerechnet (f = 1).",
    "Pipette filled above the mark: more sample than noted.": "Pipette über die Marke gefüllt: mehr Probe als notiert.",
    "Dilute 10.00 mL of vinegar to 100.0 mL in a volumetric flask.":
        "10,00 mL Essig im Messkolben auf 100,0 mL verdünnen.",
    "Pipette 20.00 mL of the dilution into a flask and add phenolphthalein.":
        "20,00 mL der Verdünnung in einen Kolben pipettieren und Phenolphthalein zugeben.",
    "Titrate with the NaOH solution to the first lasting pink. Repeat twice.":
        "Mit der Natronlauge bis zum ersten bleibenden Rosa titrieren. Zweimal wiederholen.",

    # built-in experiment: pipette calibration --------------------------------------------
    "Calibration of a 10 mL volumetric pipette": "Kalibrierung einer 10-mL-Vollpipette",
    "Check how much water a 10 mL pipette really delivers by weighing it. The water temperature gives the density, and mass divided by density gives the volume.":
        "Durch Wägung prüfen, wie viel Wasser eine 10-mL-Pipette tatsächlich abgibt. Aus der Wassertemperatur folgt die Dichte, und Masse geteilt durch Dichte ergibt das Volumen.",
    "Mass of the empty beaker": "Masse des leeren Becherglases",
    "Mass of beaker with water": "Masse des Becherglases mit Wasser",
    "Water temperature": "Wassertemperatur",
    "Delivered volume": "Abgegebenes Volumen",
    "Waiting time after draining too short: liquid still ran down the inner wall.":
        "Wartezeit nach dem Auslaufen zu kurz: Flüssigkeit lief noch an der Innenwand nach.",
    "Meniscus set below the mark.": "Meniskus unter der Marke eingestellt.",
    "Air bubble in the pipette while filling.": "Luftblase in der Pipette beim Aufziehen.",
    "Drops on the outside of the tip were not wiped off.": "Tropfen außen an der Spitze wurden nicht abgestreift.",
    "The last drop in the tip was blown out, which this pipette type does not need.":
        "Der letzte Tropfen in der Spitze wurde ausgeblasen, was bei diesem Pipettentyp nicht vorgesehen ist.",
    "Meniscus set above the mark.": "Meniskus über der Marke eingestellt.",
    "Weigh a dry beaker, note the mass.": "Ein trockenes Becherglas wiegen, Masse notieren.",
    "Fill the pipette with water above the mark and set the meniscus exactly on the mark.":
        "Pipette über die Marke mit Wasser füllen und den Meniskus genau auf die Marke einstellen.",
    "Let the water run into the beaker, touch the tip to the wall, wait the drain time.":
        "Wasser in das Becherglas laufen lassen, Spitze an die Wand halten, Wartezeit abwarten.",
    "Weigh again, note the water temperature. Repeat four more times.":
        "Erneut wiegen, Wassertemperatur notieren. Viermal wiederholen.",

    # built-in experiment: hydrate ----------------------------------------------------------
    "Mass of the empty crucible": "Masse des leeren Tiegels",
    "Crucible with hydrate": "Tiegel mit Hydrat",
    "Before heating.": "Vor dem Erhitzen.",
    "Crucible after heating": "Tiegel nach dem Erhitzen",
    "After cooling in the desiccator, constant mass.": "Nach dem Abkühlen im Exsikkator, Massenkonstanz.",
    "Molar mass of water": "Molare Masse von Wasser",
    "Water of crystallization": "Kristallwasser",
    "Not heated to constant mass: some water is still in the salt.":
        "Nicht bis zur Massenkonstanz erhitzt: Im Salz ist noch Wasser.",
    "The salt took up moisture while cooling outside the desiccator.":
        "Das Salz hat beim Abkühlen außerhalb des Exsikkators Feuchtigkeit aufgenommen.",
    "Salt spattered out of the crucible during heating.": "Beim Erhitzen ist Salz aus dem Tiegel gespritzt.",
    "Crucible not dried beforehand, so it lost mass itself.":
        "Tiegel vorher nicht ausgeglüht, sodass er selbst an Masse verlor.",
    "Heat the empty crucible, cool it in the desiccator and weigh it.":
        "Den leeren Tiegel ausglühen, im Exsikkator abkühlen lassen und wiegen.",
    "Repeat heating and weighing until the mass stays constant. Do a second sample.":
        "Erhitzen und Wiegen wiederholen, bis die Masse konstant bleibt. Eine zweite Probe bearbeiten.",

    # built-in experiment: molar volume of hydrogen -----------------------------------------
    "Molar volume of hydrogen": "Molvolumen von Wasserstoff",
    "React a weighed piece of magnesium with hydrochloric acid, collect the hydrogen in a gas syringe and convert its volume to standard conditions.":
        "Ein gewogenes Stück Magnesium mit Salzsäure umsetzen, den Wasserstoff in einem Kolbenprober auffangen und sein Volumen auf Normbedingungen umrechnen.",
    "Mass of magnesium": "Masse des Magnesiums",
    "Volume of hydrogen": "Volumen des Wasserstoffs",
    "Read after cooling.": "Nach dem Abkühlen ablesen.",
    "Room temperature": "Raumtemperatur",
    "Air pressure": "Luftdruck",
    "Molar mass of magnesium": "Molare Masse von Magnesium",
    "Standard temperature": "Normtemperatur",
    "Standard pressure": "Normdruck",
    "Molar volume at 0 °C and 1013 hPa": "Molvolumen bei 0 °C und 1013 hPa",
    "Leak at the gas syringe or the tubing.": "Undichtigkeit am Kolbenprober oder an den Schläuchen.",
    "Magnesium surface oxidised, so less metal reacted.":
        "Magnesiumoberfläche oxidiert, sodass weniger Metall reagierte.",
    "Volume read before the reaction was complete.": "Volumen abgelesen, bevor die Reaktion beendet war.",
    "Volume read while the gas was still warm from the reaction.":
        "Volumen abgelesen, während das Gas von der Reaktion noch warm war.",
    "The syringe did not start at zero.": "Der Kolbenprober stand zu Beginn nicht auf null.",
    "Part of the weighed magnesium was lost before the reaction.":
        "Ein Teil des gewogenen Magnesiums ging vor der Reaktion verloren.",
    "Weigh a short piece of clean magnesium ribbon.": "Ein kurzes Stück sauberes Magnesiumband wiegen.",
    "Connect the flask with hydrochloric acid to the gas syringe, set the syringe to zero.":
        "Den Kolben mit Salzsäure an den Kolbenprober anschließen, Kolbenprober auf null stellen.",
    "Add the magnesium, wait until the reaction stops and the gas has cooled, read the volume.":
        "Magnesium zugeben, warten, bis die Reaktion endet und das Gas abgekühlt ist, Volumen ablesen.",
    "Note room temperature and air pressure. Repeat twice.":
        "Raumtemperatur und Luftdruck notieren. Zweimal wiederholen.",

    # different substances in one step ------------------------------------------------
    "Water of crystallization in a salt hydrate": "Kristallwasser in einem Salzhydrat",
    "Heat a salt hydrate, for example blue copper sulfate, until all water of crystallization has left, and weigh the loss. The ratio of water to anhydrous salt gives the number of water molecules per formula unit. A course can give different salts to different groups.":
        "Ein Salzhydrat, zum Beispiel blaues Kupfersulfat, erhitzen, bis das gesamte Kristallwasser entwichen ist, und den Massenverlust bestimmen. Das Verhältnis von Wasser zu wasserfreiem Salz ergibt die Zahl der Wassermoleküle pro Formeleinheit. Ein Kurs kann verschiedenen Gruppen verschiedene Salze geben.",
    "Molar mass of the anhydrous salt": "Molare Masse des wasserfreien Salzes",
    "Overheated: the salt began to decompose and lost more than water.":
        "Zu stark erhitzt: Das Salz begann sich zu zersetzen und verlor mehr als nur Wasser.",
    "Add about 1 g of the salt hydrate and weigh again.": "Etwa 1 g des Salzhydrats zugeben und erneut wiegen.",
    "Heat gently until no more water escapes (copper sulfate turns white), cool in the desiccator, weigh.":
        "Vorsichtig erhitzen, bis kein Wasser mehr entweicht (Kupfersulfat wird weiß), im Exsikkator abkühlen lassen, wiegen.",
    "Water of crystallization of four salts": "Kristallwasser von vier Salzen",
    "Before adding the step, fix these:": "Bitte vor dem Hinzufügen korrigieren:",
    "How do the groups share the work?": "Wie teilen sich die Gruppen die Arbeit?",
    "Same substance for all groups": "Gleiche Substanz für alle Gruppen",
    "Every group of this step measures the same thing; each is compared with the others. Link it to an earlier step to build a chain.":
        "Alle Gruppen dieses Schritts messen dasselbe und werden miteinander verglichen. Mit einem früheren Schritt verknüpft entsteht eine Kette.",
    "Different substances": "Verschiedene Substanzen",
    "Groups get different substances or concentrations, each with its own expected result. Groups are compared by their deviation from that value, so all substances share one scale.":
        "Die Gruppen erhalten verschiedene Substanzen oder Konzentrationen, jeweils mit eigenem Erwartungswert. Verglichen wird die Abweichung von diesem Wert, sodass alle Substanzen auf einer gemeinsamen Skala liegen.",
    "For example “Water of crystallization of four salts”.": "Zum Beispiel „Kristallwasser von vier Salzen“.",
    "Substances and their groups": "Substanzen und ihre Gruppen",
    "One row per substance: its name, the result a careful group should get, the constants that differ, and the groups that work with it. Leave unused rows empty.":
        "Ein Block pro Substanz: Name, das Ergebnis, das eine sorgfältige Gruppe erhalten sollte, die abweichenden Konstanten und die Gruppen, die damit arbeiten. Nicht benötigte Blöcke leer lassen.",
    "The rows are filled with common substances for this experiment; change or empty them as you like.":
        "Die Blöcke sind mit üblichen Substanzen für diesen Versuch vorausgefüllt; ändern oder leeren Sie sie nach Bedarf.",
    "Substance {i}": "Substanz {i}",
    "for example MgSO₄·7H₂O": "zum Beispiel MgSO₄·7H₂O",
    "Groups with this substance": "Gruppen mit dieser Substanz",
    "No earlier step can pass on a value, so all values are measured by the groups.":
        "Kein früherer Schritt kann einen Wert weitergeben, daher messen die Gruppen alle Werte selbst.",
    "Substance {i}: give it a name.": "Substanz {i}: Bitte einen Namen angeben.",
    "{name}: enter the expected result as a number other than zero.":
        "{name}: Das erwartete Ergebnis als Zahl ungleich null eintragen.",
    "{name}: enter {constant} as a number.": "{name}: {constant} als Zahl eintragen.",
    "{name}: choose at least one group.": "{name}: mindestens eine Gruppe wählen.",
    "Group {code} has two substances: {a} and {b}.": "Gruppe {code} hat zwei Substanzen: {a} und {b}.",
    "Give at least two substances, each with its groups. For one substance for everybody, choose “Same substance for all groups”.":
        "Geben Sie mindestens zwei Substanzen mit ihren Gruppen an. Für eine Substanz für alle wählen Sie „Gleiche Substanz für alle Gruppen“.",
    "Substance": "Substanz",
    "Median so far": "Bisheriger Median",
    "Deviation": "Abweichung",
    "{n} substance": "{n} Substanz",
    "{n} substances": "{n} Substanzen",
    "Substances in this step": "Substanzen in diesem Schritt",
    "Your group's substance decides the constants and the expected result used for your calculation.":
        "Die Substanz Ihrer Gruppe bestimmt die Konstanten und den Erwartungswert für Ihre Berechnung.",
    "Expected for {name}: {value}, so your result is {dev} from it.":
        "Erwartet für {name}: {value}; Ihr Ergebnis weicht um {dev} davon ab.",
    "Each dot is one group, shown as its deviation from the expected value of its substance, so all substances share one scale. The shaded zone is the class median ±3 robust standard deviations ({n} groups). Your group is the pink dot.":
        "Jeder Punkt ist eine Gruppe, dargestellt als Abweichung vom Erwartungswert ihrer Substanz, sodass alle Substanzen auf einer Skala liegen. Der schattierte Bereich ist der Kursmedian ±3 robuste Standardabweichungen ({n} Gruppen). Ihre Gruppe ist der pinke Punkt.",
    "Substances compared": "Substanzen im Vergleich",
    "One row per substance. Each dot is one group, shown as its deviation from the expected value of its substance. Red dots have at least one finding. Shaded zone: class median ±3 robust standard deviations.":
        "Eine Zeile pro Substanz. Jeder Punkt ist eine Gruppe, dargestellt als Abweichung vom Erwartungswert ihrer Substanz. Rote Punkte haben mindestens einen Hinweis. Schattierter Bereich: Kursmedian ±3 robuste Standardabweichungen.",
    "Values are deviations from the expected value of each group's substance.":
        "Die Werte sind Abweichungen vom Erwartungswert der jeweiligen Substanz.",
    "Every group against the expected value of its substance": "Jede Gruppe im Vergleich zum Erwartungswert ihrer Substanz",
    "Deviation from the expected value of the substance [%]": "Abweichung vom Erwartungswert der Substanz [%]",
    "{symbol} = {value} is {dev} from the expected {expected} for {variant}. That is higher than the class, whose groups typically lie {median} from their expected value (robust z = {z}).":
        "{symbol} = {value} weicht um {dev} vom Erwartungswert {expected} für {variant} ab. Das ist höher als im Kurs, dessen Gruppen typischerweise {median} von ihrem Erwartungswert abweichen (robuster z-Wert = {z}).",
    "{symbol} = {value} is {dev} from the expected {expected} for {variant}. That is lower than the class, whose groups typically lie {median} from their expected value (robust z = {z}).":
        "{symbol} = {value} weicht um {dev} vom Erwartungswert {expected} für {variant} ab. Das ist niedriger als im Kurs, dessen Gruppen typischerweise {median} von ihrem Erwartungswert abweichen (robuster z-Wert = {z}).",
}
