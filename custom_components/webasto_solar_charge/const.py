DOMAIN = "webasto_solar_charge"

CONF_NET_POWER_ENTITY = "net_power_entity"
CONF_CP_STATE_ENTITY = "charge_point_state_entity"

CONF_MODBUS_HUB = "modbus_hub"
CONF_MODBUS_SLAVE = "modbus_slave"
CONF_MODBUS_ADDRESS = "modbus_address"

CONF_UPDATE_SECONDS = "update_seconds"

CONF_BUFFER_W = "buffer_w"
CONF_MIN_A = "min_a"
CONF_PAUSE_A = "pause_a"
CONF_MAX_A = "max_a"

DEFAULT_UPDATE_SECONDS = 30
DEFAULT_BUFFER_W = 25
DEFAULT_MIN_A = 6
DEFAULT_PAUSE_A = 5
DEFAULT_MAX_A = 16

DEFAULT_ALLOWED_CP_STATES = {1, 3, 4, 8}
