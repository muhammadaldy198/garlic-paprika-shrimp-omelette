from pathlib import Path

# One pan: sear the shrimp first, then soft curds in the same pan.

RECIPE = """Garlic-Paprika Shrimp Omelette (serves 1, 20cm nonstick pan)
Need: 3 eggs (150g), 2 tsp cold water, 1/4 tsp salt, pepper; 80g peeled raw shrimp, 1/2 tsp smoked paprika, 1 garlic clove sliced, 1 tbsp olive oil, 10g butter, 15g grated manchego, 1 tbsp parsley, 1/2 tsp lemon zest, lemon wedge.
1. Whisk eggs, water, salt 30 sec, until no white streaks.
2. Medium-high: shrimp, oil, paprika, pinch salt, 45 sec/side, pink, just C-shaped. Out; garlic 20 sec in oil, pale gold.
3. Low-medium: foaming butter, eggs in; slow sweeps edges-to-centre 60-90 sec, soft curds, glossy-wet top.
4. Shrimp, garlic, cheese, parsley, zest on half; fold, lid, heat off 30 sec. Warm plate, lemon, pepper. Golden out, custardy in.
Variations: 1) 60g crab, 1/2 tsp Old Bay, chives replace shrimp, paprika, parsley. 2) Fry 40g chorizo first, skip lemon, add 30g piquillo peppers.
Tips: 1) Water steams eggs fluffy. 2) Low heat, pull glossy: never rubbery, residual heat finishes. 3) Dry precooked filling won't weep."""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE + "\n", encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
