"""One Pan, One Perfect Omelette: fluffy, golden, never rubbery."""

TEXT = """One Pan, One Perfect Omelette (serves 1)
Ingredients: 3 eggs; 1 tbsp milk; pinch of salt; 10g butter; 30g grated cheese; chopped chives.
1. Whisk eggs, milk and salt until no streaks remain.
2. Melt butter in a nonstick pan on medium-low heat until foaming, not browning.
3. Pour in eggs; stir gently with a spatula for 60-90 seconds, pushing set edges to the centre.
4. When softly set and still glossy, scatter cheese and chives, fold in thirds, slide onto a warm plate.
Variations: mushroom-spinach (saute 60g mushrooms + handful spinach first); tomato-herb (add 1 diced tomato + basil, drain juices).
Tips: low heat prevents rubberiness; take it off while slightly wet \u2014 it finishes on the plate; warm plate, cold eggs straight from fridge whisk fluffier."""

import os


def main() -> None:
    stove = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(stove, exist_ok=True)
    pan = os.path.join(stove, "entry.txt")
    with open(pan, "w", encoding="utf-8") as chef:
        chef.write(TEXT + "\n")


if __name__ == "__main__":
    main()
