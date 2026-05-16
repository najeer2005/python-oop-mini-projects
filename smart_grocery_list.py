# Smart Grocery List Assistant

# Predefined prices for ingredients
ingredient_prices = {
    "milk": 60,
    "eggs": 10,
    "sugar": 50,
    "salt": 20,
    "oil": 100,
    "dryfruits": 150,
    "ghee": 100,
    "coffeepowders": 100
}

# Initialize data structures
pantry_items = {}
recipes = {}

def add_pantry_item(item_name, quantity):
    if item_name in pantry_items:
        pantry_items[item_name] += quantity
    else:
        pantry_items[item_name] = quantity

def view_pantry():
    print("Pantry Items:")
    for item, quantity in pantry_items.items():
        print(f"{item}: {quantity}")

def add_recipe(recipe_name, ingredients):
    recipes[recipe_name] = ingredients

def view_recipes():
    print("Recipe Items:")
    for recipe_name, ingredients in recipes.items():
        print(f"- {recipe_name}")
        for ingredient, quantity in ingredients.items():
            print(f"    {ingredient}: {quantity}")

def generate_grocery_list(selected_recipes):
    grocery_list = {}

    for recipe_name in selected_recipes:
        if recipe_name in recipes:
            for ingredient, quantity in recipes[recipe_name].items():
                if ingredient in grocery_list:
                    grocery_list[ingredient] += quantity
                else:
                    grocery_list[ingredient] = quantity
        else:
            print(f"Recipe '{recipe_name}' not found.")

    for item in pantry_items:
        if item in grocery_list:
            grocery_list[item] -= pantry_items[item]
            if grocery_list[item] <= 0:
                del grocery_list[item]

    print("### Grocery List with Estimated Costs ###")
    total_cost = 0

    for item, quantity in grocery_list.items():
        if item in ingredient_prices:
            cost = quantity * ingredient_prices[item]
            total_cost += cost
            print(f"- {item}: {quantity} x ₹{ingredient_prices[item]} = ₹{cost}")
        else:
            print(f"- {item}: {quantity} (price not available)")

    print(f"**Total Estimated Cost:** ₹{total_cost}")

def main():
    while True:
        print("\n--- Smart Grocery List Assistant ---")
        print("1. Add Item to Pantry")
        print("2. View Pantry")
        print("3. Add Recipe")
        print("4. View Recipes")
        print("5. Generate Grocery List")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            item_name = input("Enter pantry item name: ").lower()
            quantity = float(input(f"Enter quantity of {item_name}: "))
            add_pantry_item(item_name, quantity)

        elif choice == '2':
            view_pantry()

        elif choice == '3':
            recipe_name = input("Enter recipe name: ").lower()
            ingredients = {}

            while True:
                ingredient_name = input("Enter ingredient name (or 'done' to finish): ").lower()

                if ingredient_name == 'done':
                    break

                quantity = float(input(f"Enter quantity of {ingredient_name}: "))
                ingredients[ingredient_name] = quantity

            add_recipe(recipe_name, ingredients)

        elif choice == '4':
            view_recipes()

        elif choice == '5':
            selected_recipes = input("Enter recipe names separated by commas: ").lower().split(",")
            generate_grocery_list(selected_recipes)

        elif choice == '6':
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()