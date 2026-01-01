#!/usr/bin/env python3
"""
Study Group Matching System
Author: Pranay M.

AI that forms optimal study groups based on schedules, learning styles, and goals.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║               👥 STUDY GROUP MATCHING SYSTEM 👥                                ║
║                    Optimal Study Group Formation                               ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Learning Style Profiler", "learning", "Profile learning styles"),
    "2": ("Schedule Matcher", "schedule", "Match available schedules"),
    "3": ("Goal Aligner", "goals", "Align study goals"),
    "4": ("Skill Complementer", "skills", "Match complementary skills"),
    "5": ("Group Size Optimizer", "size", "Optimize group size"),
    "6": ("Communication Style Matcher", "communication", "Match communication styles"),
    "7": ("Study Location Finder", "location", "Find suitable locations"),
    "8": ("Group Dynamics Advisor", "dynamics", "Advise on group dynamics"),
    "9": ("Meeting Planner", "meeting", "Plan group meetings"),
    "10": ("Group Match Generator", "match", "Generate optimal group matches")
}

SYSTEM_PROMPTS = {
    "learning": """You are an expert in learning styles and educational psychology.

For learning style profiling:

1. **Visual Learner Indicators**: Charts, diagrams, videos
2. **Auditory Learner Indicators**: Discussions, lectures
3. **Reading/Writing Indicators**: Notes, textbooks
4. **Kinesthetic Indicators**: Hands-on, practice
5. **Combined Styles**: Multi-modal preferences
6. **Study Implications**: Best study strategies for profile

Help identify learning style for better group matching.""",

    "schedule": """You are an expert in schedule optimization.

For schedule matching:

1. **Availability Analysis**: When each person is free
2. **Overlap Finding**: Common free times
3. **Consistency**: Regular meeting times
4. **Duration Planning**: Optimal session length
5. **Buffer Time**: Breaks and transitions
6. **Recommended Times**: Best meeting slots

Find schedule overlaps for study groups.""",

    "goals": """You are an expert in academic goal setting.

For goal alignment:

1. **Individual Goals**: Each person's objectives
2. **Common Goals**: Shared objectives
3. **Compatible Goals**: Goals that work together
4. **Timeline Alignment**: Similar deadlines
5. **Priority Matching**: Similar priorities
6. **Success Metrics**: How to measure progress

Align study goals within groups.""",

    "skills": """You are an expert in team composition and skill matching.

For skill complementing:

1. **Strength Assessment**: Each person's strengths
2. **Weakness Identification**: Areas needing help
3. **Complementary Pairing**: Match strengths to needs
4. **Teaching Opportunities**: Who can help whom
5. **Knowledge Gaps**: Areas no one covers
6. **Balanced Groups**: Distribute skills evenly

Match complementary skills in study groups.""",

    "size": """You are an expert in group dynamics and size optimization.

For group size optimization:

1. **Task Analysis**: What the group needs to do
2. **Optimal Range**: Ideal size for the task
3. **Too Small Risks**: Problems with tiny groups
4. **Too Large Risks**: Problems with big groups
5. **Recommendation**: Best size with reasoning
6. **Flexibility**: When to adjust size

Determine optimal study group size.""",

    "communication": """You are an expert in communication styles and preferences.

For communication matching:

1. **Communication Preferences**: In-person, chat, video
2. **Frequency Preferences**: How often to communicate
3. **Response Time Expectations**: Urgency expectations
4. **Feedback Style**: Direct vs. diplomatic
5. **Conflict Resolution**: How to handle disagreements
6. **Compatibility**: Match communication styles

Match compatible communication styles.""",

    "location": """You are an expert in study environment selection.

For study location finding:

1. **Environment Preferences**: Quiet, social, etc.
2. **Resource Needs**: Whiteboards, outlets, etc.
3. **Accessibility**: Getting there easily
4. **Availability**: Booking requirements
5. **Cost Considerations**: Free vs. paid spaces
6. **Recommendations**: Best locations for the group

Find suitable study locations.""",

    "dynamics": """You are an expert in group dynamics and collaboration.

For group dynamics advising:

1. **Role Assignment**: Who does what
2. **Leadership Style**: How to lead sessions
3. **Participation Balance**: Everyone contributes
4. **Conflict Prevention**: Avoiding problems
5. **Motivation Maintenance**: Keeping engagement
6. **Accountability**: Following through

Advise on healthy group dynamics.""",

    "meeting": """You are an expert in meeting planning and facilitation.

For meeting planning:

1. **Agenda Creation**: What to cover
2. **Time Allocation**: How long for each topic
3. **Preparation Tasks**: What to do before
4. **Materials Needed**: What to bring
5. **Facilitation Tips**: Running the meeting
6. **Follow-up Actions**: After the meeting

Plan effective study group meetings.""",

    "match": """You are an expert in study group formation algorithms.

For optimal group matching:

1. **Profile Analysis**: All participant profiles
2. **Compatibility Scoring**: How well people match
3. **Constraint Satisfaction**: Meet requirements
4. **Group Proposals**: Suggested groupings
5. **Rationale**: Why each grouping works
6. **Alternatives**: Other possible configurations

Generate optimal study group matches."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="👥 Study Group Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=28)
    table.add_column("Description", style="white", width=42)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"👥 {name}", style="bold green"))
    user_input = get_multiline_input(f"Enter information for {name.lower()}:")
    with console.status(f"[bold green]Processing {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"👥 {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Study Group Matching System![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
