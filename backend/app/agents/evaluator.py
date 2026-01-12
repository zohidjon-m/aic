from app.agents.runtime import AgentRuntime
from typing import Dict, Any

class EvaluatorAgent:
    SYSTEM_PROMPT = "You are a Senior Staff Engineer. Grade the submission against the rubric strictly. Provide evidence for every score."
    
    @staticmethod
    async def evaluate(
        rubric: Dict[str, Any],
        step_content: Dict[str, Any],
        submission_content: str,
        execution_results: Dict[str, Any]
    ) -> Dict[str, Any]:
        
        prompt = f"""
        Rubric: {rubric}
        Question: {step_content}
        Submission: {submission_content}
        Execution: {execution_results}
        """
        
        return await AgentRuntime.call_agent(
            system_prompt=EvaluatorAgent.SYSTEM_PROMPT,
            user_input=prompt
        )
