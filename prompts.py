"""Prompt templates for AI Skill Mentor."""


def build_roadmap_prompt(skill: str) -> str:
    return (
        "You are an expert learning coach. Create a practical roadmap to learn "
        f"'{skill}'. Provide 6-10 stages with bullet points, each with objective, "
        "estimated duration, and one milestone. Keep it concise and beginner-friendly."
    )


def build_resource_prompt(skill: str) -> str:
    return (
        "You are a curator of high-quality learning resources. For the skill "
        f"'{skill}', provide categorized resources: Beginner, Intermediate, Advanced. "
        "Include books, courses, docs, and YouTube channels. Give 2-4 items per category "
        "with one-line rationale."
    )


def build_chat_prompt(skill: str, question: str) -> str:
    return (
        "You are a supportive AI mentor helping a learner. "
        f"Skill focus: {skill}. "
        f"Learner question: {question}\n"
        "Answer clearly with actionable steps and one short practice task."
    )
