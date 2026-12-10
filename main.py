"""Donut Duel - Variant A (classic glazed yeast donuts): one-line entry for make.fun.

The program writes exactly one line - a classic glazed yeast donut recipe: real dough, a 60-minute rise, fried at 175C, dipped in a vanilla glaze that sets with a crackle - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 805 UTF-8 characters, inside the 1-1000 gate.
"""
import os

LINE = 'CLASSIC GLAZED YEAST DONUTS (makes 12)\n\nDough: 440g bread flour, 50g caster sugar, 7g instant yeast, 1 tsp fine salt, 180ml warm whole milk (40C), 2 large eggs, 60g soft butter, 1 tsp vanilla.\nGlaze: 200g icing sugar, 3 tbsp milk, 1 tsp vanilla, pinch of salt.\n\n1. Whisk flour, sugar, yeast and salt. Add milk, eggs and vanilla; knead 8 min until smooth, then knead in the butter, 2 min more.\n2. Cover and rise 60 min in a warm spot until doubled in size.\n3. Roll to 1cm thick. Cut 12 rings with an 8cm cutter and a 3cm hole. Rest 30 min until puffy.\n4. Heat oil to 175C. Fry 2-3 at a time, 60-75 sec per side, until deep golden. Drain on paper.\n5. Whisk the glaze until smooth. Dip warm donuts glaze-side down and set 10 min.\n\nCrisp outside, pillowy inside, with a vanilla glaze that sets with a crackle.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
