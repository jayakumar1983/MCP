from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Tools Demo")


@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

_EMPLOYEES = {
    "1": {"name": "Alice", "position": "Engineer", "salary": 70000},
    "2": {"name": "Bob", "position": "Manager", "salary": 80000},
    "3": {"name": "Charlie", "position": "Designer", "salary": 60000}
}   

@mcp.tool()
def get_employee_info(employee_id: str) -> dict:
    """Get information about an employee by their ID."""
    return _EMPLOYEES.get(employee_id, {"error": "Employee not found"})

@mcp.tool()
def calculate_salary(employee_id: str, bonus: float) -> float:
    """Calculate the total salary of an employee including a bonus."""
    employee = _EMPLOYEES.get(employee_id)
    if employee:
        return employee["salary"] + bonus
    else:
        return 0.0


if __name__ == "__main__":
    mcp.run(transport = "stdio")


