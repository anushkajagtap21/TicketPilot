
from google import genai
from google.genai import types
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)


# Sample order database
orders = {
    "A123": "Shipped",
    "A124": "Processing",
    "A125": "Delivered",
    "A126": "Cancelled",
    "A127": "Out for delivery",
    "A128": "Pending"
}


# Python tool function
def lookup_order_status(order_id: str) -> str:
    """Check the status of a customer order."""

    if order_id in orders:
        return f"Order {order_id} status: {orders[order_id]}"

    return "Order ID not found."


# Gemini tool configuration
config = types.GenerateContentConfig(
    tools=[lookup_order_status],
    system_instruction=(
        "You are TicketPilot, a helpful customer support AI agent. "
        "Whenever a customer asks about an order status, use the "
        "lookup_order_status tool. Never guess order information."
    )
)


# AI Agent
def ticketpilot_agent(user_message):

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_message,
        config=config
    )

    return response.text


# Main program
print("\n================================")
print("       TICKETPILOT AI")
print("================================")

user_message = input("\nCustomer: ")

print("\nTicketPilot is thinking...")

try:
    answer = ticketpilot_agent(user_message)
    print("\nTicketPilot:", answer)

except Exception as e:
    print("\nError:", e)
