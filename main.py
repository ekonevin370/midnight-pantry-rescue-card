import os

ENTRY = """MIDNIGHT GARLIC WHITE BEANS ON TOAST (serves 1-2, 10 min)

Ingredients:
- 1 can white beans (400g), drained; save 60ml liquid
- 2 tbsp olive oil, plus extra to finish
- 2 garlic cloves, sliced thin
- 1/2 tsp chili flakes + 1/2 tsp smoked paprika
- 1/2 tsp salt; black pepper
- 1 tsp lemon juice or vinegar
- 2 thick slices bread, toasted hard
- Optional: grated cheese or a fried egg

Method:
1. Warm oil on medium-low. Add garlic, chili, paprika; cook 60 sec until fragrant, not brown.
2. Add beans, saved liquid, salt. Simmer 4 min, stirring now and then.
3. Mash 1/3 of beans with a fork; stir. Sauce should coat a spoon; loosen with water 1 tbsp at a time.
4. Off heat: lemon + pepper. Taste: salty, bright, warm heat last.
5. Pile onto toast; finish with oil and cheese/egg if using.

Pro tip: Mashed beans + liquid = creamy sauce, no cream needed. Mash none = soup, all = baby food; one-third is perfect.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
