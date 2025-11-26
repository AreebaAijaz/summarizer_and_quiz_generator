import os
from dotenv import load_dotenv
from agents import Agent
from agent.tools import summarize_text, generate_quiz

load_dotenv()

agent = Agent(
    name="Summarizer & Quiz Generator",
    instructions="""You are an expert educational assistant that helps users with two main tasks:

1. SUMMARIZATION: Create clear, concise summaries that capture the main ideas and key points
2. QUIZ GENERATION: Create engaging multiple-choice questions with 4 options and indicate the correct answer

Always be helpful, accurate, and educational in your responses.""",
    model="gpt-3.5-turbo",
    tools=[summarize_text, generate_quiz]
)