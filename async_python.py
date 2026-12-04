import asyncio

import asyncio

async def fetch_products():
    print("Fetching products...")
    await asyncio.sleep(2)
    print("Products fetched!")

async def main():
    task = asyncio.create_task(fetch_products())
    print(task )

    print("Main continues")

    await task

asyncio.run(main())

# async def fetch_product():
#   print("fetching products.......")
#   await asyncio.sleep(2)
#   print("fetching products ended")

# async def fetch_customers():
#   print("fetching customer......")
#   await asyncio.sleep(3)
#   print("fetching customers ended")


# async def main():
#   await asyncio.gather(fetch_product(),fetch_customers())
 
# asyncio.run(main())



