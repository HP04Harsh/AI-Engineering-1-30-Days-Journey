from fastmcp import FastMCP 
import asyncio 
import requests


mcp = FastMCP("Restaurant Tools")

@mcp.tool()
def total_bill(qty:int,price:float):
    """
    This function calculates total bill after applying discount.
    
    """

    total_price = qty * price

    if total_price == 0:
        return "Please add item properly"
    
    discount_price = total_price*(10/100)
    return total_price - discount_price   

@mcp.tool()
async def get_weather(city: str = "Nagpur") -> str:
    """
    This function calculates weather of city.

    """
    response = requests.get("https://wttr.in/{city}?format=%C+%t")
    return response.text

if __name__ == "__main__":
    mcp.run()