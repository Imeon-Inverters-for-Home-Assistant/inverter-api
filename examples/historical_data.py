from imeon_inverter_api.client import Client
import asyncio
import json
import aiohttp
# Display hourly data as a dict
async def dataset_test() -> dict:
    data = {}
    async with aiohttp.ClientSession() as session:
        # Create a client for the address of the inverter
        cli = Client("192.168.200.195", session)
        # Async authentification
        login_status = await cli.login('user@local', 'password')
        # Check authentification status
        if login_status and login_status.get('accessGranted') is True:
            # Fetch hourly data from the inverter
            data = await cli.get_data_timed('quarter')
            # Format the dict and print it
            print(json.dumps(data, indent=2, sort_keys=True))
        else:
            print(f'login failed {login_status}')
    return data

dataset = asyncio.run(dataset_test())
print(f"Final result: {dataset}")
