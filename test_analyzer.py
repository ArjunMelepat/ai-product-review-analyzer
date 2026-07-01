from analyzer import analyze_product

results = analyze_product("iPhone 17")

print()

for item in results:

    print("="*60)

    print(item["title"])

    print("Positive:", item["positive"])

    print("Negative:", item["negative"])