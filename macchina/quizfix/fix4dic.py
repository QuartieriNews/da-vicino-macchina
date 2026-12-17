"""Correzione dell'apertura (regola dei nomi) di due quiz di Prati, 4/12 sera: Una è falsa Prati 2 e Il Quizzone Prati 4.
Stesso metodo del 29/11 (apertura.py e quizzone_apertura.py); qui si aggiungono solo i due lavori."""
import sys
sys.path.insert(0, "/home/claude/quizfix")
import apertura, quizzone_apertura
apertura.LAVORI["quiz-una-e-falsa-prati-2"] = dict(tipo="falsa", q="Prati", h1="Tre cose sul quartiere Prati:", h2="Due sono vere, una è una bugia.",
                                                   voce="Tre cose sul quartiere Prati: due sono vere, una è una bugia.")
quizzone_apertura.LAVORI["quiz-quizzone-prati-4"] = dict(parola="QUARTIERE", sopra_y=412, entra=0.50, fino=6.15, riprende=6.30,
                                                         voce="Quartiere Prati, millenovecentosessantacinque. Una domanda per chi passa da piazza Cavour.")
E = "/home/claude/macchina/innesto/estratti"
quale = sys.argv[1]
if quale == "falsa":
    apertura.lavora("quiz-una-e-falsa-prati-2", f"{E}/quiz-tutti-i-reel-puntata2-b/quiz-una-e-falsa-prati-2.mp4", "/home/claude/quizfix/out-una-e-falsa-prati-2.mp4")
else:
    quizzone_apertura.lavora("quiz-quizzone-prati-4", f"{E}/quiz-tutti-i-reel-puntata4/quiz-quizzone-prati-4.mp4", "/home/claude/quizfix/out-quizzone-prati-4.mp4")
