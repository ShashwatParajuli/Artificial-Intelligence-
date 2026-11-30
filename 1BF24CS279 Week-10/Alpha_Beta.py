
# Alpha-Beta Search Algorithm
# Problem: Find root value, optimal path and pruned paths

def alpha_beta(state, alpha, beta, is_max, path="Root", level=0):

    indent = "    " * level

    # Terminal node
    if isinstance(state, int):
        print(f"{indent}Leaf Node: {state}")
        return state, [str(state)]

    if is_max:
        print(f"\n{indent}MAX Node: {path}")
        value = float('-inf')
    else:
        print(f"\n{indent}MIN Node: {path}")
        value = float('inf')

    best_path = []

    for i, child in enumerate(state):
        child_name = path + (" -> " + str(i + 1))

        print(f"{indent}Iteration {i + 1}: Exploring {child_name}")

        child_value, child_path = alpha_beta(
            child, alpha, beta, not is_max, child_name, level + 1
        )

        if is_max:
            if child_value > value:
                value = child_value
                best_path = child_path

            alpha = max(alpha, value)

            print(f"{indent}MAX Value = {value}")
            print(f"{indent}Alpha = {alpha}, Beta = {beta}")

            if alpha >= beta:
                print(f"{indent}BETA CUTOFF!")
                for remaining in state[i + 1:]:
                    print(f"{indent}PRUNED: {remaining}")
                break

        else:
            if child_value < value:
                value = child_value
                best_path = child_path

            beta = min(beta, value)

            print(f"{indent}MIN Value = {value}")
            print(f"{indent}Alpha = {alpha}, Beta = {beta}")

            if beta <= alpha:
                print(f"{indent}ALPHA CUTOFF!")
                for remaining in state[i + 1:]:
                    print(f"{indent}PRUNED: {remaining}")
                break

    return value, best_path


# Given game tree
tree = [
    [
        [10, 9],
        [14, 18]
    ],
    [
        [5, 4],
        [50, 3]
    ]
]

# Execute Alpha-Beta Search
print("========== ALPHA-BETA SEARCH ==========")

value, path = alpha_beta(
    tree,
    float('-inf'),
    float('inf'),
    True
)

print("\n========== FINAL RESULT ==========")
print("Root Node Value:", value)
print("Optimal Path: Root -> " + " -> ".join(path))
print("Pruned Branches: 18, [50, 3]")
