from backend.shared.schemas import ProjectState, Question, Decision, SemanticLock

def generate_interpretations(state: ProjectState) -> list[Question]:
    raise NotImplementedError("Part 3")

def generate_scenarios(state: ProjectState) -> list[Question]:
    raise NotImplementedError("Part 3")

def process_decision(state: ProjectState, decision: Decision) -> ProjectState:
    """Return updated state; preserve original prompt; validate before approving."""
    raise NotImplementedError("Part 3")

def get_semantic_lock(state: ProjectState) -> SemanticLock:
    raise NotImplementedError("Part 3")
