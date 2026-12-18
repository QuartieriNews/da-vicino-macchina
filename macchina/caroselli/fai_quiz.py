import sys, yaml
sys.path.insert(0, "/home/claude/macchina/caroselli")
import quiz
A = yaml.safe_load(open("/home/claude/macchina/dati/account.yaml"))
def acc_di(id_):
    for a in sorted(A, key=len, reverse=True):
        if f"-{a}-" in id_: return a
def main(solo=None):
    for f, fn in [("dati/una-e-falsa.yaml", quiz.una_e_falsa), ("dati/quizzone.yaml", quiz.quizzone)]:
        D = yaml.safe_load(open("/home/claude/macchina/caroselli/" + f))
        for id_, d in D.items():
            if solo and id_ not in solo: continue
            a = acc_di(id_)
            out = fn({"nome": A[a]["nome"], "apertura": A[a]["apertura"]}, d, f"/home/claude/macchina/caroselli/out/quiz/{id_}")
            print(id_, len(out), flush=True)
if __name__ == "__main__":
    main(sys.argv[1:] or None)
