import groq
import hf


def zero_shot_prompt(category, item):
    """
    Zero-shot:
    We don't give the AI any examples.
    """

    return f"""
Classify the following item into the category given.

Category: {category}
Item: {item}

Give a short explanation for your answer.
"""


def one_shot_prompt(category, item):
    """
    One-shot:
    We give the AI one example.
    """

    return f"""
Classify the item into the given category.

Example:-
Category: Fruit
Item: Apple
Answer: Apple is a fruit because it is an edible product that grows on a plant.

Now classify:-

Category: {category}
Item: {item}

Give a short explanation.
"""


def few_shot_prompt(category, item):
    """
    Few-shot:
    We give the AI several examples.
    """

    return f"""
Classify the item into the given category.

Here are some examples:

Example 1:-
Category: Fruit
Item: Apple
Answer: Apple is a fruit.

Example 2:-
Category: Vehicle
Item: Car
Answer: A car is a vehicle.

Example 3:-
Category: Animal
Item: Dog
Answer: A dog is an animal.

Now classify:-

Category: {category}
Item: {item}

Give a short explanation.
"""


def ask_ai(prompt):
    """
    Ask both Groq and Hugging Face.
    """
    print("\n<----------GROQ RESPONSE---------->")
 
    groq_response = groq.generate_response(prompt)

    print(groq_response)

    print("\n<----------HUGGING FACE RESPONSE---------->")

    hf_response = hf.generate_response(prompt)

    print(hf_response)


def main():

    print("=" * 60)
    print("          ZERO-SHOT, ONE-SHOT & FEW-SHOT LEARNING")
    print("=" * 60)

    print("\nChoose an option:")

    print("1. Zero-shot learning")
    print("2. One-shot learning")
    print("3. Few-shot learning")

    choice = input("\nEnter your choice (1/2/3): ")

    category = input("\nEnter a category: ")
    item = input("Enter an item: ")

    # Create the appropriate prompt

    if choice == "1":

        prompt = zero_shot_prompt(
            category,
            item
        )

    elif choice == "2":

        prompt = one_shot_prompt(
            category,
            item
        )

    elif choice == "3":

        prompt = few_shot_prompt(
            category,
            item
        )

    else:

        print("\nInvalid choice!")
        return

    print("\n\nPROMPT SENT TO AI:")
    print("-" * 60)
    print(prompt)

    # Send prompt to both AI providers
    ask_ai(prompt)


if __name__ == "__main__":
    main()