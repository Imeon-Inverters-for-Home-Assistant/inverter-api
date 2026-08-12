from imeon_inverter_api.inverter import Inverter
import asyncio
import aiohttp
import json

# Test inverter
async def _test():
    async with aiohttp.ClientSession() as session:
        i = Inverter("192.168.200.110", session)
        login_status = await i.login("user@local", "password")
        if login_status:
            await i.update()
            print(json.dumps(i._storage, indent=2, sort_keys=True))
            print(i.battery)
        else:
            print("failed login")

asyncio.run(_test())
