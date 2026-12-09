from typing import TypedDict, List, Dict, Any, Optional

class AgentState(TypedDict):
    user_request: str
    current_step: int
    max_steps: int
    action: str
    actions: List[str]
    observations: List[Dict[str, Any]]
    finished: bool
    final_answer: str
    approval: Optional[str]