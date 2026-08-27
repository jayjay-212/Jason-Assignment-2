from fastapi import APIRouter, HTTPException

from models import Assignment, AssignmentCreate
from storage import assignments, get_next_assignment_id

router = APIRouter()


@router.post("/assignments", response_model=Assignment)
def create_assignment(assignment: AssignmentCreate):
    new_id = get_next_assignment_id()

    new_assignment = Assignment(
        id=new_id,
        title=assignment.title,
        due_date=assignment.due_date,
        done=assignment.done,
    )

    assignments.append(new_assignment)

    return new_assignment


@router.get("/assignments", response_model=list[Assignment])
def get_assignments():
    return assignments


@router.get("/assignments/{assignment_id}", response_model=Assignment)
def get_assignment(assignment_id: int):
    for assignment in assignments:
        if assignment.id == assignment_id:
            return assignment

    raise HTTPException(status_code=404, detail="Assignment not found")


@router.delete("/assignments/{assignment_id}")
def delete_assignment(assignment_id: int):
    for index, assignment in enumerate(assignments):
        if assignment.id == assignment_id:
            assignments.pop(index)
            return {"message": "Assignment deleted successfully"}

    raise HTTPException(status_code=404, detail="Assignment not found")