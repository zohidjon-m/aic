from app.agents.runtime import AgentRuntime
from typing import Optional, List, Dict, Any

class SpecInterpreterAgent:
    SYSTEM_PROMPT = "You are an expert Technical Recruiter. Analyze the Job Description and extract key skills, difficulty, and constraints."
    
    @staticmethod
    async def interpret(
        role_level: str,
        company_type: str,
        tech_stacks: List[str],
        jd_text: str
    ) -> Dict[str, Any]:
        
        prompt = f"""
        Role: {role_level}
        Company: {company_type}
        Stack: {tech_stacks}
        JD: {jd_text}
        """
        
        return await AgentRuntime.call_agent(
            system_prompt=SpecInterpreterAgent.SYSTEM_PROMPT,
            user_input=prompt
        )
