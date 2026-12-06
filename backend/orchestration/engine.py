from backend.shared.schemas import ProjectState, Decision, ProjectBrief

def analyze_project(prompt: str) -> ProjectState:
    raise NotImplementedError("Part 4")

def submit_answer(project_id: str, decision: Decision) -> ProjectState:
    raise NotImplementedError("Part 4")

def generate_brief(project_id: str) -> ProjectBrief:
    raise NotImplementedError("Part 4")
