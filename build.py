import json, os
# Στατική ιστοσελίδα για το Google Business Profile. python3 build.py -> HTML αρχεία σε αυτόν τον φάκελο.
D = os.path.dirname(os.path.abspath(__file__))
NAME = 'Λογιστικό Γραφείο Νίκος Π. Χατζόγλου'
ADDR = 'Καμβουνίων 21, 501 32 Κοζάνη'
TEL1, TEL2 = '2461 102371', '6942 071829'
TEL1L, TEL2L = '+302461102371', '+306942071829'
IG = 'https://www.instagram.com/chatzoglou_accounting/'
REVIEW = 'https://share.google/jZk7BpIc2qqDYUSvH'
MAP = 'https://maps.google.com/maps?q=Καμβουνίων%2021%2C%20Κοζάνη&output=embed'
BASE = os.environ.get('SITE_URL', '')

SERVICES = [
  ('tirisi-vivlion', 'Τήρηση βιβλίων', '📒', 'Λογιστική παρακολούθηση για ελεύθερους επαγγελματίες, ατομικές επιχειρήσεις και εταιρείες στην Κοζάνη.',
   ['Τήρηση απλογραφικών και διπλογραφικών βιβλίων', 'Περιοδικές δηλώσεις ΦΠΑ και παρακράτησης', 'Διαβίβαση παραστατικών στο myDATA', 'Ενημέρωση για κάθε προθεσμία πριν λήξει', 'Ετήσιο κλείσιμο και φορολογική δήλωση επιχείρησης (Ε3)'],
   [('Πόσο συχνά πρέπει να φέρνω τα παραστατικά;', 'Ιδανικά κάθε μήνα. Έτσι οι δηλώσεις ΦΠΑ και το myDATA γίνονται εγκαίρως και δεν υπάρχουν εκπλήξεις στο τέλος της χρονιάς.'),
    ('Μπορώ να στέλνω τα παραστατικά ηλεκτρονικά;', 'Ναι. Μπορείτε να τα στέλνετε με email ή φωτογραφία από το κινητό και τα πρωτότυπα να τα φέρνετε όποτε σας βολεύει.')]),
  ('forologikes-diloseis', 'Φορολογικές δηλώσεις', '🧾', 'Φορολογικές δηλώσεις φυσικών προσώπων (Ε1, Ε2) και επιχειρήσεων στην Κοζάνη, με έλεγχο για κάθε έκπτωση που δικαιούστε.',
   ['Φορολογική δήλωση Ε1 για μισθωτούς και συνταξιούχους', 'Δήλωση ενοικίων (Ε2)', 'Δηλώσεις ελεύθερων επαγγελματιών και αγροτών', 'Έλεγχος δαπανών με κάρτα και εκπτώσεων', 'Τροποποιητικές δηλώσεις και διορθώσεις'],
   [('Τι χρειάζομαι για τη φορολογική δήλωση;', 'Τους κωδικούς Taxisnet και τα έγγραφα για ενοίκια, ιατρικά έξοδα, δωρεές ή αλλαγές στην οικογενειακή κατάσταση. Στείλτε μας μήνυμα «ΛΙΣΤΑ» και σας στέλνουμε την πλήρη λίστα.'),
    ('Τι γίνεται αν έκανα λάθος σε παλιότερη δήλωση;', 'Συνήθως διορθώνεται με τροποποιητική δήλωση. Ελάτε να δούμε μαζί την περίπτωσή σας.')]),
  ('enarxi-epixeirisis', 'Έναρξη επιχείρησης', '🚀', 'Ξεκινάτε δική σας δουλειά στην Κοζάνη; Σας καθοδηγούμε από την πρώτη μέρα: μορφή επιχείρησης, ΚΑΔ, ΕΦΚΑ και λογιστική οργάνωση.',
   ['Επιλογή νομικής μορφής (ατομική, ΙΚΕ, ΟΕ)', 'Έναρξη εργασιών στην εφορία και επιλογή ΚΑΔ', 'Εγγραφή στον ΕΦΚΑ και επιλογή ασφαλιστικής κατηγορίας', 'Οργάνωση τιμολόγησης και myDATA', 'Ενημέρωση για επιδοτήσεις και προγράμματα'],
   [('Πόσο χρόνο παίρνει η έναρξη;', 'Για ατομική επιχείρηση, συνήθως λίγες μέρες, αν υπάρχουν όλα τα απαραίτητα. Σας λέμε από την αρχή τι χρειάζεται.'),
    ('Τι να διαλέξω, ατομική ή εταιρεία;', 'Εξαρτάται από τα έσοδα, τα έξοδα και τα σχέδιά σας. Στείλτε μας μήνυμα «ΟΔΗΓΟΣ» για τα πρώτα βήματα ή κλείστε ένα ραντεβού.')]),
  ('efka-asfalistika', 'ΕΦΚΑ & ασφαλιστικά', '🏛️', 'Ασφαλιστικές εισφορές, επιλογή κατηγορίας και ρυθμίσεις οφειλών στον e-ΕΦΚΑ για ελεύθερους επαγγελματίες της Κοζάνης.',
   ['Επιλογή και αλλαγή ασφαλιστικής κατηγορίας', 'Έλεγχος εισφορών και ειδοποιητηρίων', 'Ρυθμίσεις οφειλών σε δόσεις', 'Βεβαιώσεις ασφαλιστικής ενημερότητας', 'Συμβουλές για τη σύνταξή σας'],
   [('Μπορώ να αλλάξω ασφαλιστική κατηγορία όποτε θέλω;', 'Όχι. Η επιλογή γίνεται μία φορά τον χρόνο, συνήθως ως το τέλος Ιανουαρίου για το τρέχον έτος. Μετά μένετε στην ίδια κατηγορία ως το τέλος της χρονιάς.'),
    ('Ποια κατηγορία με συμφέρει;', 'Ψηλότερη κατηγορία σημαίνει μεγαλύτερη εισφορά τώρα και μεγαλύτερη σύνταξη αργότερα. Η σωστή επιλογή εξαρτάται από την περίπτωσή σας. Στείλτε μας μήνυμα «ΚΑΤΗΓΟΡΙΑ».')]),
  ('mydata-ilektroniki-timologisi', 'myDATA & ηλεκτρονική τιμολόγηση', '💻', 'Προσαρμογή της επιχείρησής σας στο myDATA και στην υποχρεωτική ηλεκτρονική τιμολόγηση, με σωστή διαβίβαση κάθε παραστατικού.',
   ['Έλεγχος και ρύθμιση προγράμματος τιμολόγησης', 'Επιλογή παρόχου ηλεκτρονικής τιμολόγησης', 'Χρήση των δωρεάν εφαρμογών της ΑΑΔΕ', 'Συμφωνία εσόδων-εξόδων στο myDATA', 'Διόρθωση λαθών και αποκλίσεων'],
   [('Είμαι υποχρεωμένος σε ηλεκτρονική τιμολόγηση;', 'Η υποχρέωση επεκτείνεται σταδιακά σε όλες τις επιχειρήσεις. Ελάτε να ελέγξουμε μαζί ποιες προθεσμίες ισχύουν για εσάς.'),
    ('Τι γίνεται αν δεν ταιριάζουν τα έσοδα στο myDATA;', 'Οι αποκλίσεις πρέπει να διορθωθούν πριν από τη φορολογική δήλωση. Τις ελέγχουμε και τις διορθώνουμε.')]),
  ('ryhmiseis-ofeilon', 'Ρυθμίσεις οφειλών', '🤝', 'Ρυθμίσεις οφειλών σε εφορία και ΕΦΚΑ, εξωδικαστικός μηχανισμός και λύσεις για να ξαναβρείτε ρευστότητα.',
   ['Ρύθμιση οφειλών στην εφορία', 'Ρύθμιση οφειλών στον ΕΦΚΑ', 'Εξωδικαστικός μηχανισμός ρύθμισης οφειλών', 'Έλεγχος αν πληροίτε τις προϋποθέσεις', 'Παρακολούθηση ώστε να μη χαθεί η ρύθμιση'],
   [('Μπορώ να ρυθμίσω παλιές οφειλές;', 'Συχνά ναι, ανάλογα με το ύψος, την ημερομηνία και τις προϋποθέσεις κάθε ρύθμισης. Φέρτε μας τα στοιχεία και σας λέμε τι ισχύει.'),
    ('Τι γίνεται αν χάσω μια δόση;', 'Ανάλογα με τη ρύθμιση, μπορεί να χαθεί. Γι’ αυτό σας υπενθυμίζουμε τις δόσεις.')]),
]

GFAQ = [
  ('Πού βρίσκεται το γραφείο;', f'Στην {ADDR}. Καλέστε μας στο {TEL1} για ραντεβού.'),
  ('Εξυπηρετείτε και εκτός Κοζάνης;', 'Ναι. Μπορούμε να συνεργαστούμε και εξ αποστάσεως, με ηλεκτρονική αποστολή εγγράφων και τηλεφωνική επικοινωνία.'),
  ('Πώς αλλάζω λογιστή;', 'Είναι απλό και δεν χρειάζεται να κάνετε εσείς τίποτα δύσκολο. Στείλτε μας μήνυμα «ΑΛΛΑΓΗ» και σας εξηγούμε τα βήματα.'),
  ('Πόσο κοστίζει;', 'Το κόστος εξαρτάται από τον τύπο της επιχείρησης και τον όγκο των παραστατικών. Μετά από μια σύντομη γνωριμία σας δίνουμε σαφή προσφορά.'),
]

# Σελίδες προσφοράς: για πελάτες από όλη την Ελλάδα, εξ αποστάσεως.
# (slug, σύντομος τίτλος, εικονίδιο, kicker, H1, περιγραφή, τίτλος λίστας, λίστα, βήματα, ερωτήσεις, θέμα φόρμας)
TALK = ('Δωρεάν πρώτη συζήτηση', 'Μας λέτε τι κάνετε και τι σας απασχολεί. Χωρίς χρέωση και χωρίς δέσμευση.')
OFFERS = [
  ('logistis-ex-apostaseos', 'Λογιστής εξ αποστάσεως', '🇬🇷', 'ΣΕ ΟΛΗ ΤΗΝ ΕΛΛΑΔΑ', 'Λογιστής <span>εξ αποστάσεως</span> για ελεύθερους επαγγελματίες',
   'Λογιστική παρακολούθηση για ατομικές επιχειρήσεις και ελεύθερους επαγγελματίες σε όλη την Ελλάδα, χωρίς να έρχεστε στο γραφείο.',
   'Τι κάνουμε από απόσταση',
   ['Τήρηση βιβλίων και δηλώσεις ΦΠΑ', 'myDATA: διαβίβαση και έλεγχος αποκλίσεων', 'Φορολογική δήλωση επιχείρησης και ατομική (Ε1, Ε3)', 'ΕΦΚΑ: κατηγορία, εισφορές και ρυθμίσεις', 'Ενημέρωση για κάθε προθεσμία πριν λήξει'],
   [TALK, ('Σαφής προσφορά', 'Σας λέμε τι αναλαμβάνουμε και πόσο κοστίζει, πριν ξεκινήσουμε.'), ('Εξουσιοδότηση', 'Μας δίνετε πρόσβαση ως λογιστές σας μέσα από το myAADE. Σας καθοδηγούμε στο τηλέφωνο.'), ('Συνεργασία', 'Στέλνετε τα παραστατικά ηλεκτρονικά ή με φωτογραφία από το κινητό.')],
   [('Χρειάζεται να έρθω στην Κοζάνη;', 'Όχι για τις συνηθισμένες εργασίες. Αν κάτι απαιτεί φυσική παρουσία σε υπηρεσία, σας το λέμε από πριν.'),
    ('Για ποιους ταιριάζει;', 'Κυρίως για όσους εκδίδουν παραστατικά ηλεκτρονικά: ελεύθερους επαγγελματίες, παροχή υπηρεσιών, e-shop και δημιουργούς περιεχομένου.'),
    ('Πόσο κοστίζει;', 'Εξαρτάται από τη δραστηριότητα και τον όγκο των παραστατικών. Μετά την πρώτη συζήτηση, που είναι δωρεάν, σας δίνουμε σαφή προσφορά.')],
   'Λογιστής εξ αποστάσεως'),
  ('paketo-neas-epixeirisis', 'Πακέτο νέας επιχείρησης', '🚀', 'ΝΕΕΣ ΕΠΙΧΕΙΡΗΣΕΙΣ', 'Πακέτο <span>νέας επιχείρησης</span>',
   'Ανοίγετε ατομική επιχείρηση; Έναρξη, ΕΦΚΑ, myDATA και υποστήριξη στους πρώτους μήνες, όλα μαζί, σε όλη την Ελλάδα.',
   'Τι περιλαμβάνει',
   ['Συζήτηση για τη μορφή της επιχείρησης πριν την έναρξη', 'Επιλογή ΚΑΔ και έναρξη εργασιών', 'Εγγραφή στον ΕΦΚΑ και επιλογή ασφαλιστικής κατηγορίας', 'Οργάνωση τιμολόγησης και myDATA', 'Υποστήριξη στις πρώτες δηλώσεις και προθεσμίες'],
   [TALK, ('Σχέδιο έναρξης', 'Σας γράφουμε τι χρειάζεται, με ποια σειρά και τι κοστίζει.'), ('Έναρξη', 'Αναλαμβάνουμε τη διαδικασία και σας εξηγούμε κάθε βήμα.'), ('Πρώτοι μήνες', 'Ελέγχουμε μαζί τα πρώτα παραστατικά και τις πρώτες δηλώσεις.')],
   [('Να μιλήσουμε πριν ή μετά την έναρξη;', 'Καλύτερα πριν. Η επιλογή ΚΑΔ, η ημερομηνία έναρξης και η ασφαλιστική κατηγορία επηρεάζουν το τι θα πληρώσετε.'),
    ('Έχω ήδη κάνει έναρξη. Με αφορά;', 'Ναι. Ελέγχουμε αν όλα έγιναν σωστά και συνεχίζουμε από εκεί.'),
    ('Γίνεται χωρίς να έρθω στο γραφείο;', 'Για ατομική επιχείρηση, στις περισσότερες περιπτώσεις ναι. Αν η δραστηριότητά σας χρειάζεται ειδική άδεια ή παρουσία σε υπηρεσία, σας το λέμε από την αρχή.')],
   'Νέα επιχείρηση'),
  ('allagi-logisti', 'Αλλαγή λογιστή', '🔄', 'ΑΛΛΑΓΗ ΛΟΓΙΣΤΗ', 'Αλλαγή λογιστή, <span>χωρίς μπέρδεμα</span>',
   'Θέλετε να αλλάξετε λογιστή; Αναλαμβάνουμε τη μετάβαση για ατομικές επιχειρήσεις και ελεύθερους επαγγελματίες, σε όλη την Ελλάδα.',
   'Τι αναλαμβάνουμε',
   ['Λίστα με τα αρχεία που πρέπει να πάρετε', 'Συνεννόηση με τον προηγούμενο λογιστή, αν το θέλετε', 'Καθοδήγηση για την αλλαγή εξουσιοδότησης στο myAADE', 'Έλεγχο για εκκρεμείς δηλώσεις και αποκλίσεις στο myDATA', 'Πρόγραμμα με τις επόμενες προθεσμίες σας'],
   [TALK, ('Παραλαβή αρχείων', 'Βιβλία, δηλώσεις και ό,τι εκκρεμεί, με μια έτοιμη λίστα.'), ('Εξουσιοδότηση', 'Ανακαλείτε την παλιά και δίνετε τη νέα. Ισχύει μόλις την αποδεχθούμε.'), ('Έλεγχος', 'Κοιτάμε τι έχει υποβληθεί και τι μένει.')],
   [('Πότε μπορώ να αλλάξω λογιστή;', 'Όποτε θέλετε. Το πιο απλό είναι στο τέλος ενός τριμήνου ΦΠΑ ή στην αρχή της χρονιάς.'),
    ('Θα χαθεί κάποια προθεσμία;', 'Στην αρχή καταγράφουμε ποιες δηλώσεις τρέχουν και ποιος θα υποβάλει την καθεμία, ώστε να μη μείνει κάτι στη μέση.'),
    ('Τι να ζητήσω από τον προηγούμενο λογιστή;', 'Βιβλία εσόδων-εξόδων, υποβληθείσες δηλώσεις, παραστατικά και τυχόν ρυθμίσεις οφειλών. Σας στέλνουμε πλήρη λίστα.')],
   'Αλλαγή λογιστή'),
]

CSS = """
:root{--pink:#E5679A;--dark:#282F37;--dark2:#353d46;--ink:#1f252b;--muted:#5b636c;--bg:#f6f5f4;--card:#fff}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter,system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif;color:var(--ink);background:var(--bg);line-height:1.6}
a{color:inherit}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
header{background:var(--dark);color:#fff;position:sticky;top:0;z-index:10}
header .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;height:64px}
.brand{font-weight:800;text-decoration:none;font-size:17px;line-height:1.2}.brand span{color:var(--pink)}
nav a{color:#dfe3e7;text-decoration:none;margin-left:18px;font-size:15px}nav a:hover{color:var(--pink)}
.btn{display:inline-block;background:var(--pink);color:var(--dark);font-weight:800;text-decoration:none;padding:14px 22px;border-radius:40px}
.btn.ghost{background:transparent;color:#fff;border:2px solid #fff}
.hero{background:radial-gradient(circle at 70% 30%,#46505b,#282F37 60%);color:#fff;padding:64px 0 56px}
.hero h1{font-size:clamp(30px,5vw,50px);line-height:1.1;font-weight:900;margin-bottom:16px}.hero h1 span{color:var(--pink)}
.hero p{font-size:19px;color:#d3d8dd;max-width:640px;margin-bottom:26px}
.hero .cta{display:flex;flex-wrap:wrap;gap:12px}
.kicker{display:inline-block;background:var(--pink);color:var(--dark);font-weight:800;font-size:13px;letter-spacing:.5px;padding:6px 14px;border-radius:30px;margin-bottom:16px}
section{padding:56px 0}
h2{font-size:clamp(24px,3.4vw,34px);font-weight:900;margin-bottom:10px}
.lead{color:var(--muted);margin-bottom:28px;max-width:680px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px}
.card{background:var(--card);border-radius:20px;padding:24px;box-shadow:0 6px 24px rgba(0,0,0,.06);text-decoration:none;display:block;transition:transform .15s}
a.card:hover{transform:translateY(-3px)}
.card .ic{font-size:34px}.card h3{margin:10px 0 6px;font-size:20px}.card p{color:var(--muted);font-size:15px}
.card .more{color:var(--pink);font-weight:800;font-size:14px;margin-top:10px;display:inline-block}
.dark{background:var(--dark);color:#fff}.dark .lead{color:#c9cfd5}
.steps{counter-reset:s;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px}
.step{background:var(--dark2);border-radius:20px;padding:22px}
.step:before{counter-increment:s;content:counter(s);display:inline-flex;width:40px;height:40px;border-radius:50%;background:var(--pink);color:var(--dark);font-weight:900;align-items:center;justify-content:center;margin-bottom:10px}
.step h3{font-size:18px;margin-bottom:4px}.step p{color:#c9cfd5;font-size:15px}
ul.check{list-style:none;margin:10px 0 0}ul.check li{padding:6px 0 6px 32px;position:relative}
ul.check li:before{content:'✓';position:absolute;left:0;top:5px;width:22px;height:22px;border-radius:50%;background:var(--pink);color:var(--dark);font-weight:900;font-size:13px;display:flex;align-items:center;justify-content:center}
details{background:var(--card);border-radius:16px;padding:18px 20px;margin-bottom:10px;box-shadow:0 4px 16px rgba(0,0,0,.05)}
summary{font-weight:800;cursor:pointer}details p{margin-top:8px;color:var(--muted)}
.contact{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:22px;align-items:start}
.contact .card a{color:var(--pink);font-weight:800;text-decoration:none}
iframe{width:100%;height:320px;border:0;border-radius:20px}
.review{background:linear-gradient(135deg,#fff,#fde9f1);border-radius:24px;padding:30px;text-align:center}
.review .stars{font-size:30px;color:#f4b400;letter-spacing:4px}
footer{background:#1b2026;color:#aab1b8;font-size:14px;padding:30px 0}footer a{color:#fff}
.callbar{position:fixed;bottom:0;left:0;right:0;display:none;background:var(--pink);text-align:center;padding:14px;font-weight:900;color:var(--dark);text-decoration:none;z-index:20}
.crumb{font-size:14px;color:#c9cfd5;margin-bottom:10px}.crumb a{color:#fff}
.msg{max-width:640px}.msg label{display:block;font-weight:800;margin:14px 0 6px}
.msg input,.msg select{width:100%;font:inherit;padding:12px 14px;border:1px solid #c5cad0;border-radius:12px;background:#fff;color:var(--ink)}
.msg input:focus,.msg select:focus{outline:3px solid var(--pink);outline-offset:1px}
.msg .cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:20px}.msg button{font:inherit;font-weight:800;cursor:pointer;border:2px solid var(--dark);background:#fff;color:var(--dark);padding:12px 20px;border-radius:40px}
.msg .note{font-size:14px;color:var(--muted);margin-top:12px}
@media(max-width:760px){nav{display:none}.callbar{display:block}body{padding-bottom:52px}}
"""

def org_ld(area=None):
    return {"@context": "https://schema.org", "@type": "AccountingService", "name": NAME,
            "image": f"{BASE}/og.png" if BASE else None, "telephone": TEL1L, "url": BASE or None,
            "address": {"@type": "PostalAddress", "streetAddress": "Καμβουνίων 21", "addressLocality": "Κοζάνη",
                        "postalCode": "50132", "addressRegion": "Δυτική Μακεδονία", "addressCountry": "GR"},
            "areaServed": area or ["Κοζάνη", "Νομός Κοζάνης", "Δυτική Μακεδονία", "Ελλάδα"], "sameAs": [IG],
            "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s[1]}} for s in SERVICES]}

def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def clean(o):
    if isinstance(o, dict): return {k: clean(v) for k, v in o.items() if v is not None}
    if isinstance(o, list): return [clean(v) for v in o]
    return o

def page(fn, title, desc, body, ld):
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(clean(x), ensure_ascii=False)}</script>' for x in ld)
    canon = f'<link rel="canonical" href="{BASE}/{"" if fn == "index.html" else fn}">' if BASE else ''
    html = f'''<!doctype html><html lang="el"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">{canon}
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<meta property="og:image" content="og.png"><link rel="icon" href="favicon.svg"><style>{CSS}</style>{lds}</head><body>
<header><div class="wrap"><a class="brand" href="index.html">Λογιστικό Γραφείο<br><span>Νίκος Π. Χατζόγλου</span></a>
<nav><a href="index.html#ypiresies">Υπηρεσίες</a><a href="index.html#pos">Πώς δουλεύουμε</a><a href="index.html#faq">Ερωτήσεις</a><a href="index.html#epikoinonia">Επικοινωνία</a></nav>
<a class="btn" href="tel:{TEL1L}">📞 {TEL1}</a></div></header>
{body}
<footer><div class="wrap"><strong style="color:#fff">{NAME}</strong><br>{ADDR} · <a href="tel:{TEL1L}">{TEL1}</a> · <a href="tel:{TEL2L}">{TEL2}</a> · <a href="{IG}">Instagram</a><br>
<span style="font-size:12px">Οι πληροφορίες της σελίδας είναι γενικές και δεν αντικαθιστούν προσωπική συμβουλή.</span></div></footer>
<a class="callbar" href="tel:{TEL1L}">📞 Καλέστε μας: {TEL1}</a></body></html>'''
    open(os.path.join(D, fn), 'w', encoding='utf-8').write(html)

def faq_html(items):
    return ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items)

contact = f'''<section id="epikoinonia"><div class="wrap"><h2>Επικοινωνία</h2><p class="lead">Ελάτε στο γραφείο, καλέστε μας ή στείλτε μήνυμα στο Instagram.</p>
<div class="contact"><div class="card"><h3>📍 Διεύθυνση</h3><p>{ADDR}</p><h3 style="margin-top:16px">📞 Τηλέφωνα</h3>
<p><a href="tel:{TEL1L}">{TEL1}</a> · <a href="tel:{TEL2L}">{TEL2}</a></p><h3 style="margin-top:16px">💬 Μήνυμα</h3>
<p><a href="{IG}">@chatzoglou_accounting</a></p></div>
<iframe title="Χάρτης" loading="lazy" src="{MAP}"></iframe></div></div></section>'''

cards = ''.join(f'<a class="card" href="{s[0]}.html"><div class="ic">{s[2]}</div><h3>{s[1]}</h3><p>{s[3]}</p><span class="more">Περισσότερα →</span></a>' for s in SERVICES)
offer_cards = ''.join(f'<a class="card" href="{o[0]}.html"><div class="ic">{o[2]}</div><h3>{o[1]}</h3><p>{o[5]}</p><span class="more">Περισσότερα →</span></a>' for o in OFFERS)
home = f'''<div class="hero"><div class="wrap"><span class="kicker">ΛΟΓΙΣΤΗΣ ΣΤΗΝ ΚΟΖΑΝΗ</span>
<h1>Λογιστικές και φοροτεχνικές υπηρεσίες στην <span>Κοζάνη</span></h1>
<p>Τήρηση βιβλίων, φορολογικές δηλώσεις, ΕΦΚΑ, myDATA και έναρξη επιχείρησης. Προσωπική εξυπηρέτηση και ενημέρωση για κάθε προθεσμία, πριν λήξει.</p>
<div class="cta"><a class="btn" href="tel:{TEL1L}">📞 Καλέστε μας</a><a class="btn ghost" href="{IG}">💬 Στείλτε μήνυμα</a></div></div></div>
<section id="ypiresies"><div class="wrap"><h2>Υπηρεσίες</h2><p class="lead">Ό,τι χρειάζεται ένας ελεύθερος επαγγελματίας, μια μικρή επιχείρηση ή ένα νοικοκυριό στην Κοζάνη.</p><div class="grid">{cards}</div></div></section>
<section style="padding-top:0"><div class="wrap"><h2>Για επιχειρήσεις σε όλη την Ελλάδα</h2><p class="lead">Εξυπηρετούμε νέες επιχειρήσεις και ελεύθερους επαγγελματίες και εξ αποστάσεως. Η πρώτη συζήτηση είναι δωρεάν.</p><div class="grid">{offer_cards}</div></div></section>
<section class="dark" id="pos"><div class="wrap"><h2>Πώς δουλεύουμε</h2><p class="lead">Απλά και καθαρά, χωρίς εκπλήξεις.</p><div class="steps">
<div class="step"><h3>Γνωριμία</h3><p>Ένα σύντομο ραντεβού ή τηλεφώνημα για την περίπτωσή σας.</p></div>
<div class="step"><h3>Σαφής πρόταση</h3><p>Σας λέμε τι αναλαμβάνουμε και πόσο κοστίζει, από την αρχή.</p></div>
<div class="step"><h3>Οργάνωση</h3><p>Στέλνετε τα παραστατικά όπως σας βολεύει, ακόμα και από το κινητό.</p></div>
<div class="step"><h3>Ενημέρωση</h3><p>Σας ειδοποιούμε για κάθε προθεσμία και πληρωμή εγκαίρως.</p></div></div></div></section>
<section><div class="wrap"><div class="review"><div class="stars">★★★★★</div><h2>Είστε ήδη πελάτης μας;</h2>
<p class="lead" style="margin:0 auto 18px">Η γνώμη σας βοηθά άλλους να μας βρουν. Αφήστε μας μια σύντομη αξιολόγηση στο Google.</p>
<a class="btn" href="{REVIEW}">Γράψτε αξιολόγηση</a></div></div></section>
<section id="faq"><div class="wrap"><h2>Συχνές ερωτήσεις</h2><p class="lead">Οι ερωτήσεις που ακούμε πιο συχνά στο γραφείο.</p>{faq_html(GFAQ)}</div></section>
{contact}'''
page('index.html', f'Λογιστής Κοζάνη | {NAME}', 'Λογιστικό γραφείο στην Κοζάνη (Καμβουνίων 21): τήρηση βιβλίων, φορολογικές δηλώσεις, ΕΦΚΑ, myDATA, έναρξη επιχείρησης. Καλέστε 2461 102371.',
     home, [org_ld(), faq_ld(GFAQ)])

for slug, title, ic, desc, items, faq in SERVICES:
    others = ''.join(f'<a class="card" href="{s[0]}.html"><div class="ic">{s[2]}</div><h3>{s[1]}</h3><span class="more">Περισσότερα →</span></a>' for s in SERVICES if s[0] != slug)[:]
    body = f'''<div class="hero"><div class="wrap"><div class="crumb"><a href="index.html">Αρχική</a> › {title}</div><span class="kicker">{ic} ΚΟΖΑΝΗ</span>
<h1>{title} στην <span>Κοζάνη</span></h1><p>{desc}</p>
<div class="cta"><a class="btn" href="tel:{TEL1L}">📞 {TEL1}</a><a class="btn ghost" href="{IG}">💬 Μήνυμα</a></div></div></div>
<section><div class="wrap"><h2>Τι αναλαμβάνουμε</h2><ul class="check">{''.join(f'<li>{i}</li>' for i in items)}</ul></div></section>
<section style="padding-top:0"><div class="wrap"><h2>Συχνές ερωτήσεις</h2>{faq_html(faq)}</div></section>
<section class="dark"><div class="wrap"><h2>Δείτε και</h2><div class="grid" style="margin-top:18px">{others}</div></div></section>
{contact}'''
    page(f'{slug}.html', f'{title} Κοζάνη | {NAME}', f'{desc} Καλέστε 2461 102371.', body, [org_ld(), faq_ld(faq)])

def msg_form(topic):
    opts = ''.join(f'<option{" selected" if o[10] == topic else ""}>{o[10]}</option>' for o in OFFERS) + '<option>Κάτι άλλο</option>'
    return f"""<section id="minima"><div class="wrap"><h2>Ζητήστε δωρεάν πρώτη συζήτηση</h2><p class="lead">Συμπληρώστε τρία πράγματα και ετοιμάζουμε το μήνυμα. Το στέλνετε εσείς με SMS ή στο Instagram.</p>
<form class="card msg" onsubmit="return false"><label for="n">Όνομα</label><input id="n" autocomplete="given-name">
<label for="t">Τι σας ενδιαφέρει</label><select id="t">{opts}</select>
<label for="d">Επάγγελμα και πόλη</label><input id="d" placeholder="π.χ. γραφίστρια, Βόλος">
<div class="cta"><a class="btn" id="sms" href="sms:{TEL2L}">Στείλτε SMS</a><button type="button" id="ig">Αντιγραφή και άνοιγμα Instagram</button></div>
<p class="note" id="st" role="status">Η σελίδα δεν αποθηκεύει τα στοιχεία σας. Μη γράψετε ΑΦΜ ή κωδικούς.</p></form></div></section>
<script>(function(){{var g=function(i){{return document.getElementById(i)}},s=g('sms'),st=g('st');
function m(){{var n=g('n').value.trim(),d=g('d').value.trim();return 'Καλησπέρα σας'+(n?', με λένε '+n:'')+'. Ενδιαφέρομαι για: '+g('t').value+'.'+(d?' Επάγγελμα και πόλη: '+d+'.':'')+' Θα ήθελα τη δωρεάν πρώτη συζήτηση.'}}
function u(){{s.href='sms:{TEL2L}?&body='+encodeURIComponent(m())}}
['n','t','d'].forEach(function(i){{g(i).addEventListener('input',u)}});u();
g('ig').addEventListener('click',function(){{var w=window.open('https://ig.me/m/chatzoglou_accounting','_blank'),x=m();
var bad=function(){{st.textContent='Αντιγράψτε το μήνυμα: '+x}};
if(navigator.clipboard)navigator.clipboard.writeText(x).then(function(){{st.textContent='Το μήνυμα αντιγράφηκε. Κάντε επικόλληση στο Instagram.'}},bad);else bad()}})}})()</script>"""

for slug, title, ic, kick, h1, desc, lt, items, steps, faq, topic in OFFERS:
    others = ''.join(f'<a class="card" href="{o[0]}.html"><div class="ic">{o[2]}</div><h3>{o[1]}</h3><span class="more">Περισσότερα →</span></a>' for o in OFFERS if o[0] != slug)
    st = ''.join(f'<div class="step"><h3>{a}</h3><p>{b}</p></div>' for a, b in steps)
    body = f"""<div class="hero"><div class="wrap"><div class="crumb"><a href="index.html">Αρχική</a> › {title}</div><span class="kicker">{kick}</span>
<h1>{h1}</h1><p>{desc}</p>
<div class="cta"><a class="btn" href="#minima">Δωρεάν πρώτη συζήτηση</a><a class="btn ghost" href="tel:{TEL2L}">📞 {TEL2}</a></div></div></div>
<section><div class="wrap"><h2>{lt}</h2><ul class="check">{''.join(f'<li>{i}</li>' for i in items)}</ul></div></section>
<section class="dark"><div class="wrap"><h2>Πώς γίνεται</h2><div class="steps" style="margin-top:18px">{st}</div></div></section>
{msg_form(topic)}
<section style="padding-top:0"><div class="wrap"><h2>Συχνές ερωτήσεις</h2>{faq_html(faq)}</div></section>
<section class="dark"><div class="wrap"><h2>Δείτε και</h2><div class="grid" style="margin-top:18px;color:var(--ink)">{others}</div></div></section>
{contact}"""
    page(f'{slug}.html', f'{title} σε όλη την Ελλάδα | Νίκος Π. Χατζόγλου', desc, body, [org_ld(['Ελλάδα']), faq_ld(faq)])

open(os.path.join(D, 'favicon.svg'), 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#282F37"/><text x="32" y="43" font-size="30" font-family="Arial" font-weight="900" text-anchor="middle" fill="#E5679A">ΝΧ</text></svg>')
urls = ['index.html'] + [s[0] + '.html' for s in SERVICES] + [o[0] + '.html' for o in OFFERS]
if BASE:
    open(os.path.join(D, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
        ''.join(f'<url><loc>{BASE}/{"" if u == "index.html" else u}</loc></url>' for u in urls) + '</urlset>')
    open(os.path.join(D, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
print('ok', len(urls), 'σελίδες')
