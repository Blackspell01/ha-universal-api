from homeassistant import config_entries

class RestApiConfigFlow(config_entries.ConfigFlow, domain="universal_api"):
    """Config Flow für die grafische Einrichtung."""
    VERSION = 1

    async def async_step_user(self, user_input=None):
        if self._async_current_entries():
            return self.async_abort(reason="Nur eine Instanz dieser Integration ist erlaubt.")
        else:
            return self.async_create_entry(title="Universal REST API", data={})
