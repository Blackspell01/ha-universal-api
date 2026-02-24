from homeassistant.core import HomeAssistant, ServiceCall, ServiceResponse, SupportsResponse
from homeassistant.helpers.aiohttp_client import async_get_clientsession

async def async_setup_entry(hass: HomeAssistant, entry) -> bool:

    async def handle_request(call: ServiceCall) -> ServiceResponse:

        url = call.data["url"]
        method = call.data.get("method").lower()
        payload = call.data.get("payload")
        headers = call.data.get("headers")
        session = async_get_clientsession(hass)
        
        async with session.request(method, url, json=payload, headers=headers) as resp:
            try:
                content = await resp.json(content_type=None)
            except Exception:
                content = await resp.text()

            return {
                "status": resp.status,
                "content": content,
                "headers": dict(resp.headers),
            }

    hass.services.async_register(
        "universal_api",
        "universal_request",
        handle_request,
        supports_response=SupportsResponse.OPTIONAL,
    )
    return True

async def async_unload_entry(hass: HomeAssistant, entry) -> bool:
    hass.services.async_remove("universal_api", "universal_request")
    return True