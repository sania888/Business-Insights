from visualize import run_visual_insight
import os

menu = [
    "Sales by Year", "Sales by Month", "Sales by City", "Sales by Country",
    "Sales by Category", "Sales by Subcategory", "Highest Revenue Category",
    "Lowest Profit Margin", "High Profit Potential", "Recommendations",
    "Discount vs Profit", "Profit by Discount Range", "Customer Segments",
    "Shipping Efficiency"
]

while True:
    print("\n📊 BUSINESS INSIGHTS MENU:")
    for i, item in enumerate(menu, 1):
        print(f"{i}. {item}")
    print("0. Exit")

    user_input = input("👉 Enter your choice (0 to exit): ").strip()

    # ✅ Input validation
    if not user_input.isdigit():
        print("❌ Please enter a number between 0 and 14.")
        continue

    choice = int(user_input)
    if choice == 0:
        print("👋 Exiting. Thank you for coming, Goodbye!")
        break

    try:
        result = run_visual_insight(choice)
        print("🔍 Debug Output from Insight:", result)

        if not result or not isinstance(result, dict):
            print("❌ Invalid result format: Not a dictionary.")
            continue

        # ✅ Print insight if available
        if "insight" in result:
            print("\n🧠 Insight:")
            print(result["insight"])
        else:
            print("⚠️ No textual insight provided.")

        # ✅ Ask to save graph if available
        if "graph" in result and isinstance(result["graph"], str):
            save_input = input("\n💾 Do you want to save this graph? (y/n): ").strip().lower()
            if save_input == "y":
                filename = input("📝 Enter filename to save (e.g., output.txt): ").strip()
                os.makedirs("public", exist_ok=True)
                with open(os.path.join("public", filename), "w", encoding="utf-8") as f:
                    f.write(result["graph"])
                print(f"✅ Saved to public/{filename}")
        else:
            print("⚠️ No graph data to save or display.")

    except Exception as e:
        print(f"❌ Error during analysis: {e}")
