"""Apertura con «quartiere Prati» per due Una è falsa di Prati (16/12), stesso metodo del 29/11 e del 4/12."""
import sys
sys.path.insert(0, "/home/claude/quizfix")
import apertura
apertura.LAVORI["quiz-una-e-falsa-prati-1"] = dict(tipo="falsa", q="Prati", h1="Tre cose sul quartiere Prati.", h2="Una me la sono inventata.",
                                                   voce="Tre cose sul quartiere Prati. Una me la sono inventata.")
apertura.LAVORI["quiz-una-e-falsa-prati-3"] = dict(tipo="falsa", q="Prati", h1="Conosci davvero il quartiere Prati?", h2="Una di queste tre è falsa.",
                                                   voce="Conosci davvero il quartiere Prati? Una di queste tre è falsa.")
E = "/home/claude/macchina/innesto/estratti"
src = {"quiz-una-e-falsa-prati-1": f"{E}/quiz-tutti-i-reel-puntata1-b/quiz-una-e-falsa-prati-1.mp4",
       "quiz-una-e-falsa-prati-3": f"{E}/quiz-tutti-i-reel-puntata3-c/quiz-una-e-falsa-prati-3.mp4"}
for rid in sys.argv[1:]:
    apertura.lavora(rid, src[rid], f"/home/claude/ritocchi/out/{rid}.mp4")
