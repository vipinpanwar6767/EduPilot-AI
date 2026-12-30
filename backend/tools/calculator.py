def calculate_remaining_budget(
    budget: int,
    course_fee: int
) -> dict:

    """Calculate the remaining budget after paying a course fee."""

    if budget < 0 or course_fee < 0:
        raise ValueError(
            "Budget and course fee cannot be negative."
        )

    remaining_budget = budget - course_fee

    return {
        "budget": budget,
        "course_fee": course_fee,
        "remaining_budget": remaining_budget,
        "affordable": remaining_budget >= 0
    }


if __name__ == "__main__":

    result = calculate_remaining_budget(10000, 12000)

    print(result)