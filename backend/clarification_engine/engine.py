from backend.shared.schemas import ProjectState, Dependency, Question

def map_dependencies(state: ProjectState) -> list[Dependency]:
    raise NotImplementedError("Part 2")

def generate_questions(state: ProjectState) -> list[Question]:
    raise NotImplementedError("Part 2")

def rank_questions(state: ProjectState) -> list[Question]:
    """Rank applicable open questions, including interpretation and scenario cards."""
    raise NotImplementedError("Part 2")
