import asyncio
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import AsyncSessionLocal
from app.db.models import Submission, Step, Session
from app.db.models.execution import ExecutionResult
from app.db.models.evaluation import Evaluation
from app.agents.safety import SafetyAgent
from app.agents.evaluator import EvaluatorAgent

async def process_submission_pipeline(ctx, session_id: int, step_id: int, submission_id: int):
    """
    Main pipeline for processing a candidate's submission.
    1. Exec Code (if code) via Judge0
    2. Safety Checks
    3. Retrieval (RAG)
    4. Evaluation (LLM)
    5. Update Scorecard & State
    """
    print(f"Processing submission {submission_id} for session {session_id}, step {step_id}")
    
    async with AsyncSessionLocal() as db:
        step = await db.get(Step, step_id)
        if not step:
            print("Step not found")
            return

        # 1. Mock Code Execution
        # In Milestone 6 we will implement the real Judge0 client
        execution_result = ExecutionResult(
            submission_id=submission_id,
            test_results_json={"passed": True, "details": "Mock passed"},
            stdout="Hello World",
            stderr="",
            time_ms=10,
            memory_kb=1024
        )
        db.add(execution_result)
        
        # 2. Safety Check
        safety_result = await SafetyAgent.check(submission.annotated_content)
        if not safety_result.get("allowed", True):
             # Handle block
             pass

        # 3. Agent Evaluation
        rubric = {} # Load from step/template
        eval_result = await EvaluatorAgent.evaluate(
             rubric=rubric,
             step_content=step.content_json,
             submission_content=submission.annotated_content,
             execution_results=execution_result.test_results_json
        )

        evaluation = Evaluation(
            step_id=step_id,
            rubric_scores_json=eval_result.get("scores", {}),
            overall_score=5.0, # Calculate real score
            evidence_json=eval_result.get("evidence", {}),
            feedback=eval_result.get("feedback", "No feedback"),
            confidence=0.95
        )
        db.add(evaluation)
        
        step.status = "SCORED"
        
        # Determine next step (Simple logic for now: just finish if it was the last step)
        # In real app, Orchestrator decides here based on max steps / time
        
        await db.commit()
        print(f"Submission {submission_id} processed successfully.")
