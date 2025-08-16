from dotenv import load_dotenv
from agents import Agent, Runner, function_tool, set_tracing_disabled
import rich


# memory "database"
database = []

@function_tool  
def create_item(item: str) -> str:
    """Creates a new item in the database. Provide the item content as a string."""
    database.append(item)
    return f"🆕 Item created successfully. ID: {len(database)-1}"

@function_tool  
def read_item(item_id: str) -> str: 
    """Retrieves an item from the database. Provide the numeric ID of the item."""
    try:
        item_id = int(item_id)
        item = database[item_id]
        return f"📖 Item with ID {item_id}: '{item}'"
    except (ValueError, TypeError):
        return "⚠️ Error: Item ID must be a number"
    except IndexError:
        return "⚠️ Error: Item not found"

@function_tool  
def update_item(item_id: str, new_content: str) -> str:  
    """Updates an existing item. Provide the item ID and new content."""
    try:
        item_id = int(item_id)  
        database[item_id] = new_content
        return f"🔄 Item {item_id} updated successfully"
    except (ValueError, TypeError):
        return "⚠️ Error: Item ID must be a number"
    except IndexError:
        return "⚠️ Error: Item not found"

@function_tool  
def delete_item(item_id: str) -> str:  
    """Deletes an item from the database. Provide the numeric ID of the item."""
    try:
        item_id = int(item_id)  
        del database[item_id]
        return f"🗑️ Item {item_id} deleted successfully"
    except (ValueError, TypeError):
        return "⚠️ Error: Item ID must be a number"
    except IndexError:
        return "⚠️ Error: Item not found"

load_dotenv()
set_tracing_disabled(disabled=True)

agent = Agent(
    model="gpt-4.1-mini",
    name="crud_agent",
    instructions="You are a helpful assistant with CRUD operations. When asked to manage data, use the provided tools.",
    tools=[create_item, read_item, update_item, delete_item]
)

while True:
    command = input("🔍 Enter command (create, read, update, delete, exit): ").strip().lower()

    if command == "create":
        item = input("✏️ Enter item to create: ")
        res = Runner.run_sync(agent, f"Create a new item called '{item}'")
        rich.print(res.final_output)

    elif command == "read":
        item_id = input("🔍 Enter item ID to read: ")  
        res = Runner.run_sync(agent, f"Read item with ID {item_id}")
        rich.print(res.final_output)

    elif command == "update":
        item_id = input("✏️ Enter item ID to update: ")  
        new_content = input("📝 Enter new content: ")
        res = Runner.run_sync(agent, f"Update item {item_id} to '{new_content}'")
        rich.print(res.final_output)

    elif command == "delete":
        item_id = input("🗑️ Enter item ID to delete: ")  # Keep as string
        res = Runner.run_sync(agent, f"Delete item with ID {item_id}")
        rich.print(res.final_output)

    elif command == "exit":
        rich.print("🚪 Exiting the program.")
        break

    else:
        rich.print("❌ Invalid command. Please try again.")

    rich.print("📦 Current database:", database)