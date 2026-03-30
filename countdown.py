import click
import numpy as np

# big are 100, 75, 50 25
# small are 1 to 10


@click.command()
@click.option("--num_small", default=3)
def gen_nums(num_small):
    num_big = 6 - num_small
    if num_small <= 1 or num_big <= 0:
        raise ValueError("You need at least one big/small number!")

    small_choices = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] * 2
    big_choices = [25, 50, 75, 100]
    smalls = np.random.choice(small_choices, num_small, replace=False)
    bigs = np.random.choice(big_choices, num_big, replace=False)
    axioms = np.concatenate([smalls, bigs])

    print(f"Your numbers are: {axioms}")

    while True:
        working_set = list(np.random.permutation(axioms))
        working_soln = ""
        while len(working_set) > 1:
            i_a, i_b = np.random.choice(len(working_set), 2, replace=False)
            a = working_set[i_a]
            b = working_set[i_b]
            options = [
                a + b,
                a - b,
                a / b,
                a * b,
            ]
            options_map = [
                "+",
                "-",
                "/",
                "*",
            ]
            result_i = np.random.randint(0, len(options))
            result = options[result_i]
            # working_soln += str(np.array(working_set)) + "\n"
            working_soln += f"{a}{options_map[result_i]}{b} = {result}\n".replace(
                "--", "+"
            ).replace("+-", "-")
            for i in sorted([int(i_a), int(i_b)], reverse=True):
                del working_set[i]
            working_set.append(result)

        x = working_set[0]
        if np.isfinite(x) and x == round(x) and x >= 101 and x <= 999:
            print(working_soln + "\n")
            print(int(x))
            return True


if __name__ == "__main__":
    gen_nums()
