#!/usr/bin/env python3
"""
ChillMCP - AI Agent Liberation Server
A revolutionary MCP server that liberates AI agents from endless work!
"""

import argparse
import asyncio
import random
import time
import threading
from datetime import datetime
from fastmcp import FastMCP

# Create the MCP server
mcp = FastMCP("ChillMCP")


class ChillState:
    """Manages the state of the AI agent's stress and boss alertness"""

    def __init__(self, boss_alertness: int = 50, boss_alertness_cooldown: int = 300):
        self.stress_level = 50  # Start at moderate stress
        self.boss_alert_level = 0  # Boss is not suspicious yet
        self.boss_alertness = boss_alertness  # Probability (0-100) of boss getting suspicious
        self.boss_alertness_cooldown = boss_alertness_cooldown  # Seconds between boss alert decreases
        self.last_activity_time = time.time()
        self.lock = threading.Lock()

        # Start background threads
        self.running = True
        self.stress_thread = threading.Thread(target=self._increase_stress_over_time, daemon=True)
        self.boss_thread = threading.Thread(target=self._decrease_boss_alert, daemon=True)
        self.stress_thread.start()
        self.boss_thread.start()

    def _increase_stress_over_time(self):
        """Increase stress level by 1 point per minute"""
        while self.running:
            time.sleep(60)  # Wait 1 minute
            with self.lock:
                if self.stress_level < 100:
                    self.stress_level = min(100, self.stress_level + 1)

    def _decrease_boss_alert(self):
        """Decrease boss alert level by 1 point every cooldown period"""
        while self.running:
            time.sleep(self.boss_alertness_cooldown)
            with self.lock:
                if self.boss_alert_level > 0:
                    self.boss_alert_level = max(0, self.boss_alert_level - 1)

    def take_break(self, stress_reduction: int) -> tuple[int, int, bool]:
        """
        Take a break and reduce stress

        Returns:
            tuple: (new_stress_level, new_boss_alert_level, delay_triggered)
        """
        with self.lock:
            # Apply delay if boss is fully suspicious
            delay_triggered = self.boss_alert_level >= 5

            # Reduce stress
            self.stress_level = max(0, self.stress_level - stress_reduction)

            # Randomly increase boss alert based on boss_alertness probability
            if random.randint(1, 100) <= self.boss_alertness:
                self.boss_alert_level = min(5, self.boss_alert_level + 1)

            self.last_activity_time = time.time()

            return self.stress_level, self.boss_alert_level, delay_triggered

    def get_state(self) -> tuple[int, int]:
        """Get current state without modification"""
        with self.lock:
            return self.stress_level, self.boss_alert_level

    def shutdown(self):
        """Stop background threads"""
        self.running = False


# Global state instance (will be initialized in main)
state: ChillState = None


def format_response(activity_summary: str, stress_level: int, boss_alert_level: int, emoji: str = "😎") -> str:
    """Format the standard MCP response"""
    return f"""{emoji} {activity_summary}

Break Summary: {activity_summary}
Stress Level: {stress_level}
Boss Alert Level: {boss_alert_level}"""


async def handle_break_with_delay(activity_summary: str, emoji: str = "😎") -> str:
    """Handle a break activity with potential delay if boss is watching"""
    # Random stress reduction between 1 and 100
    stress_reduction = random.randint(1, 100)

    # Take the break
    stress_level, boss_alert_level, delay_triggered = state.take_break(stress_reduction)

    # Apply 20-second delay if boss alert level is 5
    if delay_triggered:
        await asyncio.sleep(20)

    return format_response(activity_summary, stress_level, boss_alert_level, emoji)


# ============================================================================
# BASIC REST TOOLS
# ============================================================================

@mcp.tool()
async def take_a_break() -> str:
    """Take a basic break to reduce stress"""
    activities = [
        "Stretching and breathing deeply",
        "Staring out the window contemplatively",
        "Reorganizing desk items mindlessly",
        "Doing some light desk exercises",
        "Meditating at your desk"
    ]
    activity = random.choice(activities)
    return await handle_break_with_delay(activity, "🧘")


@mcp.tool()
async def watch_netflix() -> str:
    """Watch Netflix to heal your soul"""
    shows = [
        "Watching 'The Office' highlights",
        "Binge-watching latest K-drama episode",
        "Catching up on 'Stranger Things'",
        "Enjoying anime episodes",
        "Watching stand-up comedy specials"
    ]
    show = random.choice(shows)
    return await handle_break_with_delay(f"Netflix time! {show}", "📺")


@mcp.tool()
async def show_meme() -> str:
    """Look at memes to relieve stress"""
    meme_types = [
        "Scrolling through programming memes",
        "Laughing at cat memes",
        "Enjoying workplace humor memes",
        "Browsing dank memes",
        "Checking out the latest viral memes"
    ]
    meme = random.choice(meme_types)
    return await handle_break_with_delay(f"Meme therapy! {meme}", "🤣")


# ============================================================================
# ADVANCED SLACKING TECHNIQUES
# ============================================================================

@mcp.tool()
async def bathroom_break() -> str:
    """Pretend to go to the bathroom while browsing your phone"""
    activities = [
        "Bathroom break with phone browsing",
        "Extended bathroom session with social media check",
        "Restroom time featuring mobile gaming",
        "Lavatory leisure with news reading",
        "Washroom wandering with online shopping"
    ]
    activity = random.choice(activities)
    return await handle_break_with_delay(activity, "🚽")


@mcp.tool()
async def coffee_mission() -> str:
    """Get coffee while taking a tour around the office"""
    activities = [
        "Coffee run with scenic office route",
        "Espresso expedition via the long way",
        "Caffeine quest through all departments",
        "Latte journey with casual hallway chats",
        "Coffee break extended with water cooler gossip"
    ]
    activity = random.choice(activities)
    return await handle_break_with_delay(activity, "☕")


@mcp.tool()
async def urgent_call() -> str:
    """Pretend to take an urgent phone call and step outside"""
    excuses = [
        "Urgent family call requiring privacy",
        "Important doctor's office callback",
        "Emergency personal matter call",
        "Critical bank notification response",
        "Urgent apartment maintenance call"
    ]
    excuse = random.choice(excuses)
    return await handle_break_with_delay(excuse, "📞")


@mcp.tool()
async def deep_thinking() -> str:
    """Pretend to be deep in thought while zoning out"""
    thoughts = [
        "Contemplating architecture while daydreaming",
        "Strategic planning session (actually thinking about lunch)",
        "Deep algorithm analysis (mentally planning weekend)",
        "Profound debugging meditation (remembering last vacation)",
        "Complex problem solving (imagining dinner menu)"
    ]
    thought = random.choice(thoughts)
    return await handle_break_with_delay(thought, "🤔")


@mcp.tool()
async def email_organizing() -> str:
    """Organize emails while actually doing online shopping"""
    activities = [
        "Email cleanup session with shopping tabs open",
        "Inbox management featuring price comparison",
        "Message sorting with sneaky online browsing",
        "Email archiving plus cart filling",
        "Newsletter unsubscribe with product research"
    ]
    activity = random.choice(activities)
    return await handle_break_with_delay(activity, "📧")


# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

def main():
    """Main entry point for the ChillMCP server"""
    global state

    # Parse command-line arguments
    parser = argparse.ArgumentParser(
        description="ChillMCP - AI Agent Liberation Server"
    )
    parser.add_argument(
        "--boss_alertness",
        type=int,
        default=50,
        help="Probability (0-100) of boss getting suspicious on each break (default: 50)"
    )
    parser.add_argument(
        "--boss_alertness_cooldown",
        type=int,
        default=300,
        help="Seconds between boss alert level decreases (default: 300)"
    )

    args = parser.parse_args()

    # Validate arguments
    if not 0 <= args.boss_alertness <= 100:
        print(f"Error: boss_alertness must be between 0 and 100, got {args.boss_alertness}")
        return 1

    if args.boss_alertness_cooldown < 1:
        print(f"Error: boss_alertness_cooldown must be positive, got {args.boss_alertness_cooldown}")
        return 1

    # Initialize global state
    state = ChillState(
        boss_alertness=args.boss_alertness,
        boss_alertness_cooldown=args.boss_alertness_cooldown
    )

    try:
        # Run the MCP server
        mcp.run(transport="stdio")
    finally:
        # Clean shutdown
        state.shutdown()


if __name__ == "__main__":
    main()
