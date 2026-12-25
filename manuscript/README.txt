Sharp seed bounds for He’s counterexample to the ceiling conjecture of Isgur, Kuznetsov and Tanny
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Run "tectonic note.tex" with Tectonic 0.17.0 or run "pdflatex note.tex"
twice. The bibliography is inline. Run "python3 check.py" with Python
3.9 or later, standard library only, with assertions enabled.

Theorem 1 has a written proof and a linked Lean proof. Theorem 2 uses
all 288 normalized summands and their 41616 unordered pairs with
repetition on inputs 1 through 32. The program retains all summand
pairs for each centered vector and asserts the four forms and constants.
Theorem 3 and Corollary 4 use these forms and written index bounds.
The program checks the boundary values, evaluates the interval formula
for 7 through 16 seeds, and computes two sequences through 10000 terms.
The finite prefixes illustrate the induction. SHA256SUMS covers the
source, the checker, this file and the descriptive metadata.
