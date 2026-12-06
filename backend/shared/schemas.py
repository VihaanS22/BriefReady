"""Proposed shared contracts. Agree on changes together before modifying."""
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

class Contract(BaseModel):
    model_config = ConfigDict(extra="forbid")

class Requirement(Contract):
    id: str
    description: str
    status: Literal["confirmed", "unclear", "missing"]
    source: Literal["client_prompt", "client_decision", "ai_suggestion"]
    evidence: str | None = None
    decision_id: str | None = None
    unresolved: list[str] = Field(default_factory=list)
    polarity: Literal["include", "exclude", "undecided"] = "undecided"

class Dependency(Contract):
    prerequisite_id: str
    dependent_id: str
    condition: str | None = None
    kind: Literal["hard", "soft", "conditional", "unverified"] = "unverified"

class Option(Contract):
    id: str
    label: str
    implications: list[str] = Field(default_factory=list)

class Question(Contract):
    id: str
    requirement_ids: list[str]
    text: str
    kind: Literal["clarification", "interpretation", "scenario"] = "clarification"
    answer_type: Literal["choice", "text", "number", "date", "boolean"]
    options: list[Option] = Field(default_factory=list)
    why: str = ""
    impact: int = Field(default=1, ge=1, le=5)
    risk: int = Field(default=1, ge=1, le=5)
    effort: int = Field(default=1, ge=1, le=5)
    priority: float = 0
    status: Literal["open", "answered", "deferred", "inactive"] = "open"

class Decision(Contract):
    id: str
    question_id: str
    answer: str | int | float | bool | None = None
    action: Literal["approve", "reject", "defer"]
    requirement_ids: list[str] = Field(default_factory=list)

class SemanticLock(Contract):
    must_implement: list[str] = Field(default_factory=list)
    must_not_implement: list[str] = Field(default_factory=list)
    requires_approval: list[str] = Field(default_factory=list)

class ProjectState(Contract):
    project_id: str
    original_prompt: str
    requirements: list[Requirement] = Field(default_factory=list)
    dependencies: list[Dependency] = Field(default_factory=list)
    questions: list[Question] = Field(default_factory=list)
    decisions: list[Decision] = Field(default_factory=list)

class Deliverable(Contract):
    description: str
    requirement_ids: list[str]
    status: Literal["ready", "blocked"]
    acceptance_criteria: list[str] = Field(default_factory=list)

class ProjectBrief(Contract):
    project_id: str
    original_prompt: str
    requirements: list[Requirement]
    decisions: list[Decision]
    open_questions: list[Question]
    deliverables: list[Deliverable]
    implementation_plan: list[str]
    semantic_lock: SemanticLock
    markdown: str
