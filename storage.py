from models import Assignment


assignments: list[Assignment] = []

next_assignment_id = 1


def get_next_assignment_id():
    global next_assignment_id

    assignment_id = next_assignment_id
    next_assignment_id += 1

    return assignment_id