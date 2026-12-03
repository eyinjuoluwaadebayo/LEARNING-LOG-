def is_balanced(expression):
    stack = []

    opening_brackets = "([{"
    closing_brackets = ")]}"

    matching_brackets = {
        ")": "(",
        "]": "[",
        "}": "{"
    }

    for bracket in expression:

        if bracket in opening_brackets:
            stack.append(bracket)

        elif bracket in closing_brackets:

            if not stack:
                return False

            last_opening = stack.pop()

            if last_opening != matching_brackets[bracket]:
                return False

    return len(stack) == 0

    
if __name__ == "__main__":
    print(is_balanced("{[()]}"))
    print(is_balanced("([)]"))
    print(is_balanced("((()))"))
    print(is_balanced("{[(]}"))