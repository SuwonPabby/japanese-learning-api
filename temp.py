import asyncio
from supabase import acreate_client


async def test():
    client = await acreate_client(
        "https://tobkaurknuxocvjepnck.supabase.co",
        "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InRvYmthdXJrbnV4b2N2amVwbmNrIiwicm9sZSI6ImFub24iLCJpYXQiOjE3Njg1MDA1NzAsImV4cCI6MjA4NDA3NjU3MH0.0oRq5Sy1CBfvUI-tjf9O8fGsk_C3-DFY96nKEBf5zmQ",
    )
    result = await client.table("lessons").select("*").execute()
    print(result.data)


asyncio.run(test())
